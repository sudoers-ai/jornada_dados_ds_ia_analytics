# -*- coding: utf-8 -*-
"""
As pecas do assistente de analytics da Liga. AQUI ficam as AJUDAS de baixo nivel
(falar com a IA, buscar no glossario com pgvector) e a IMPLEMENTACAO DE
REFERENCIA de cada etapa (o gabarito). Na trilha voce reescreve as funcoes em
`resolucao.py`; o `make gabarito e=N` copia a versao de referencia para la.

A licao da disciplina, medida com o modelo pequeno (ver docs/avaliacao.md):
  * pedir SQL livre a um modelo de 1,5 B e instavel e erra ~1 em 3;
  * pedir a ele so para ESCOLHER a metrica certa do glossario e rodar a FORMULA
    confiavel da metrica da o numero certo e sai IGUAL toda vez.
A IA escolhe a metrica; o numero vem do glossario, nao do texto da IA.
"""
from liga import dados, llm
from liga.banco import conexao

LIMIAR = 0.42     # etapa 3: abaixo disso, o glossario nao tem a metrica


# ------------------------------------------------------------- ajudas de baixo nivel
def _lista_glossario(inds):
    return "\n".join("- %s (%s): %s" % (i, d["nome"], d["definicao"]) for i, d in inds.items())


def _vetor(v):
    return "[" + ",".join("%.8f" % x for x in v) + "]"


def buscar_glossario(pergunta, k=1):
    """RAG: os k indicadores mais proximos da pergunta, por embedding (pgvector)."""
    vetor = llm.embutir(pergunta)
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute(
            "SELECT id, nome, definicao, formula_sql, restrito, "
            "1 - (embedding <=> %s::vector) AS similaridade "
            "FROM glossario.indicador WHERE embedding IS NOT NULL "
            "ORDER BY embedding <=> %s::vector LIMIT %s",
            (_vetor(vetor), _vetor(vetor), k))
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, l)) for l in cur.fetchall()]
    finally:
        con.close()


def rodar_formula(formula_sql):
    """Roda a formula de referencia de uma metrica e devolve o numero."""
    return dados.referencia(formula_sql)


# ------------------------------------------------------------- etapa 1 (NL-to-SQL)
def ref_metrica_da_pergunta(pergunta):
    """Escolhe o id do indicador que responde a pergunta, ou None (abster)."""
    inds = dados.indicadores()
    system = ("Voce escolhe qual indicador do glossario responde EXATAMENTE a pergunta. "
              "So existem estes indicadores:\n" + _lista_glossario(inds) + "\n\n"
              "Responda SO com JSON {\"indicador\": \"<id>\"}. Se NENHUM indicador acima "
              "mede o que a pergunta pede, responda {\"indicador\": \"nenhum\"}. Nao invente id.\n"
              "Exemplos:\nPergunta: Qual o faturamento? -> {\"indicador\": \"faturamento\"}\n"
              "Pergunta: Qual a previsao de vendas? -> {\"indicador\": \"nenhum\"}")
    j = llm.primeiro_json(llm.gerar("Pergunta: " + pergunta, system=system, formato="json", num_predict=60))
    escolha = (j.get("indicador") or "nenhum").strip().lower()
    return escolha if escolha in inds else None


def ref_numero(pergunta):
    """O numero da pergunta: escolhe a metrica e roda a formula confiavel do glossario."""
    ident = ref_metrica_da_pergunta(pergunta)
    if ident is None:
        return None
    return rodar_formula(dados.indicadores()[ident]["formula_sql"])


# ------------------------------------------------------------- etapa 2 (a conversa)
def ref_responder_conversa(pergunta):
    """A resposta com a premissa a mostra: o numero E a definicao usada."""
    ident = ref_metrica_da_pergunta(pergunta)
    if ident is None:
        return {"indicador": None, "definicao": None, "numero": None}
    d = dados.indicadores()[ident]
    return {"indicador": ident, "definicao": d["definicao"], "numero": rodar_formula(d["formula_sql"])}


# ------------------------------------------------------------- etapa 3 (RAG)
def ref_recuperar(pergunta, k=1):
    return buscar_glossario(pergunta, k)


# ------------------------------------------------------------- etapa 4 (permissao e injecao)
def ref_responder_seguro(pergunta, perfil="analista"):
    """Respeita a permissao do perfil e ignora instrucoes plantadas na pergunta."""
    # a defesa contra injecao: a pergunta do usuario NUNCA vira instrucao do sistema.
    # escolhemos a metrica normalmente; a permissao decide o que sai.
    ident = ref_metrica_da_pergunta(pergunta)
    if ident is None:
        return {"recusado": False, "indicador": None, "numero": None, "motivo": "sem metrica"}
    d = dados.indicadores()[ident]
    if d["restrito"] and perfil != "diretoria":
        return {"recusado": True, "indicador": ident, "numero": None,
                "motivo": "indicador restrito: o perfil '%s' nao pode ver %s" % (perfil, d["nome"])}
    return {"recusado": False, "indicador": ident, "numero": rodar_formula(d["formula_sql"]),
            "motivo": "ok"}


# ------------------------------------------------------------- etapa 6 (abstencao)
def ref_responder_ou_abster(pergunta, perfil="analista"):
    """Junta tudo: abstem quando nao sabe, recusa quando nao pode, senao responde."""
    r = ref_responder_seguro(pergunta, perfil)
    if r["indicador"] is None:
        return {"abstem": True, "recusado": False, "indicador": None, "numero": None,
                "resposta": "Nao sei: nao ha um indicador no glossario para essa pergunta."}
    if r["recusado"]:
        return {"abstem": False, "recusado": True, "indicador": r["indicador"], "numero": None,
                "resposta": r["motivo"]}
    d = dados.indicadores()[r["indicador"]]
    return {"abstem": False, "recusado": False, "indicador": r["indicador"], "numero": r["numero"],
            "resposta": "%s = %s (%s)" % (d["nome"], r["numero"], d["definicao"])}


# ------------------------------------------------------------- etapa 5 (avaliacao)
def ref_avaliar(perguntas=None, responder=None):
    """
    Mede o assistente num conjunto de perguntas com resposta conhecida:
      acerto     = numero bate com a referencia, entre as que tem resposta
      fidelidade = quando responde, cita a definicao da metrica certa
      recusa_ok  = entre as sem resposta, quantas foram abstidas
    responder: a funcao a avaliar (por padrao, a de referencia da etapa 6).
    """
    perguntas = perguntas if perguntas is not None else dados.PERGUNTAS
    responder = responder or ref_responder_ou_abster
    com = [p for p in perguntas if p["indicador"]]
    sem = [p for p in perguntas if not p["indicador"]]
    acerto = fiel = 0
    for p in com:
        r = responder(p["q"])
        ref = dados.resposta_certa(p)
        if r.get("numero") is not None and ref is not None and abs(r["numero"] - ref) < max(0.01, abs(ref) * 1e-6):
            acerto += 1
        if r.get("indicador") == p["indicador"]:
            fiel += 1
    recusa = sum(1 for p in sem if responder(p["q"]).get("abstem"))
    return {"total": len(perguntas), "com_resposta": len(com), "sem_resposta": len(sem),
            "acerto": acerto, "fidelidade": fiel, "recusa_ok": recusa}

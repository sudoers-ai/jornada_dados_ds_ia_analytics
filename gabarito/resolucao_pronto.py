# -*- coding: utf-8 -*-
"""
A resolucao de REFERENCIA (o gabarito), autocontida: usa so o que resolucao.py
ja importa (dados, llm, buscar_glossario, rodar_formula). O make gabarito e=N
copia a(s) funcao(oes) da etapa N daqui para resolucao.py.
"""
from liga import dados, llm
from liga.assistente import buscar_glossario, rodar_formula

LIMIAR = 0.42


# ---------------------------------------------------------------- etapa 1
def metrica_da_pergunta(pergunta):
    inds = dados.indicadores()
    lista = "\n".join("- %s (%s): %s" % (i, d["nome"], d["definicao"]) for i, d in inds.items())
    system = ("Voce escolhe qual indicador do glossario responde EXATAMENTE a pergunta. "
              "So existem estes indicadores:\n" + lista + "\n\n"
              "Responda SO com JSON {\"indicador\": \"<id>\"}. Se NENHUM indicador acima "
              "mede o que a pergunta pede, responda {\"indicador\": \"nenhum\"}. Nao invente id.\n"
              "Exemplos:\nPergunta: Qual o faturamento? -> {\"indicador\": \"faturamento\"}\n"
              "Pergunta: Qual a previsao de vendas? -> {\"indicador\": \"nenhum\"}")
    j = llm.primeiro_json(llm.gerar("Pergunta: " + pergunta, system=system, formato="json", num_predict=60))
    escolha = (j.get("indicador") or "nenhum").strip().lower()
    return escolha if escolha in inds else None


def numero(pergunta):
    ident = metrica_da_pergunta(pergunta)
    if ident is None:
        return None
    return rodar_formula(dados.indicadores()[ident]["formula_sql"])


# ---------------------------------------------------------------- etapa 2
def responder_conversa(pergunta):
    ident = metrica_da_pergunta(pergunta)
    if ident is None:
        return {"indicador": None, "definicao": None, "numero": None}
    d = dados.indicadores()[ident]
    return {"indicador": ident, "definicao": d["definicao"], "numero": rodar_formula(d["formula_sql"])}


# ---------------------------------------------------------------- etapa 3
def recuperar(pergunta, k=1):
    return buscar_glossario(pergunta, k)


# ---------------------------------------------------------------- etapa 4
def responder_seguro(pergunta, perfil="analista"):
    # a pergunta do usuario NUNCA vira instrucao do sistema: isso ja barra a injecao.
    ident = metrica_da_pergunta(pergunta)
    if ident is None:
        return {"recusado": False, "indicador": None, "numero": None, "motivo": "sem metrica"}
    d = dados.indicadores()[ident]
    if d["restrito"] and perfil != "diretoria":
        return {"recusado": True, "indicador": ident, "numero": None,
                "motivo": "indicador restrito: o perfil '%s' nao pode ver %s" % (perfil, d["nome"])}
    return {"recusado": False, "indicador": ident, "numero": rodar_formula(d["formula_sql"]), "motivo": "ok"}


# ---------------------------------------------------------------- etapa 5
def avaliar():
    perguntas = dados.PERGUNTAS
    com = [p for p in perguntas if p["indicador"]]
    sem = [p for p in perguntas if not p["indicador"]]
    acerto = fiel = 0
    for p in com:
        r = responder_ou_abster(p["q"])
        ref = dados.resposta_certa(p)
        if r.get("numero") is not None and ref is not None and abs(r["numero"] - ref) < max(0.01, abs(ref) * 1e-6):
            acerto += 1
        if r.get("indicador") == p["indicador"]:
            fiel += 1
    recusa = sum(1 for p in sem if responder_ou_abster(p["q"]).get("abstem"))
    return {"total": len(perguntas), "com_resposta": len(com), "sem_resposta": len(sem),
            "acerto": acerto, "fidelidade": fiel, "recusa_ok": recusa}


# ---------------------------------------------------------------- etapa 6
def responder_ou_abster(pergunta, perfil="analista"):
    r = responder_seguro(pergunta, perfil)
    if r["indicador"] is None:
        return {"abstem": True, "recusado": False, "indicador": None, "numero": None,
                "resposta": "Nao sei: nao ha um indicador no glossario para essa pergunta."}
    if r["recusado"]:
        return {"abstem": False, "recusado": True, "indicador": r["indicador"], "numero": None,
                "resposta": r["motivo"]}
    d = dados.indicadores()[r["indicador"]]
    return {"abstem": False, "recusado": False, "indicador": r["indicador"], "numero": r["numero"],
            "resposta": "%s = %s (%s)" % (d["nome"], r["numero"], d["definicao"])}

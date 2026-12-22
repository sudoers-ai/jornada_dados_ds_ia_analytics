# -*- coding: utf-8 -*-
"""
As pecas do assistente de analytics da Liga. AQUI ficam as AJUDAS de baixo nivel
(falar com a IA, buscar no glossario com pgvector). Na trilha voce escreve as
funcoes em `resolucao.py`.

A licao da disciplina, medida com o modelo pequeno (ver docs/avaliacao.md):
  * pedir SQL livre a um modelo de 1,5 B erra na maioria das vezes;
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

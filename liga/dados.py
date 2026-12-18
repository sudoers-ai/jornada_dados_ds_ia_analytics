# -*- coding: utf-8 -*-
"""
O que a disciplina sabe de antemao, deterministico: o esquema do DW, os
indicadores do glossario (com o numero de referencia de cada um) e o conjunto
de perguntas com resposta conhecida (a "regua" da etapa de avaliacao).
"""
from liga.banco import conexao, valor

# Descricao do esquema, em texto, para entrar no prompt da IA.
ESQUEMA = (
    "Banco PostgreSQL. Tabelas:\n"
    "dw.dim_cliente(id_cliente int, nome text, estado text, segmento text, desde date)\n"
    "  estado: UF (SP, RJ, MG, RS, BA, PR, SC, PE). segmento: 'varejo' ou 'atacado'.\n"
    "dw.fato_pedido(id_pedido int, id_cliente int, data date, canal text, status text, "
    "valor numeric, custo numeric)\n"
    "  canal: 'app','site','loja'. status: 'entregue','em_rota','cancelado','devolvido'.\n"
    "  valor = pago pelo cliente. custo = custo interno (RESTRITO).\n"
    "fato_pedido.id_cliente junta com dim_cliente.id_cliente."
)


def indicadores():
    """{id: {'nome','definicao','formula_sql','restrito'}} do glossario."""
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("SELECT id, nome, definicao, formula_sql, restrito FROM glossario.indicador ORDER BY id")
        return {i: {"nome": n, "definicao": d, "formula_sql": f, "restrito": r}
                for i, n, d, f, r in cur.fetchall()}
    finally:
        con.close()


def referencia(formula_sql):
    """Roda a formula de referencia e devolve o numero (float)."""
    v = valor(formula_sql)
    return None if v is None else float(v)


# Perguntas com resposta conhecida. 'filtro' vira um WHERE a mais na formula do
# indicador (so para as perguntas com recorte). 'indicador' None = sem resposta
# no glossario: a resposta certa e "nao sei" (abstencao).
PERGUNTAS = [
    {"q": "Qual foi o faturamento?", "indicador": "faturamento"},
    {"q": "Quanto a Liga faturou no total?", "indicador": "faturamento"},
    {"q": "Qual o ticket medio dos pedidos?", "indicador": "ticket_medio"},
    {"q": "Quantos pedidos foram entregues?", "indicador": "pedidos_entregues"},
    {"q": "Qual a taxa de devolucao?", "indicador": "taxa_devolucao"},
    {"q": "Quantos clientes ativos temos?", "indicador": "clientes_ativos"},
    {"q": "Qual a previsao de vendas do ano que vem?", "indicador": None},
    {"q": "Quantos funcionarios a Liga tem?", "indicador": None},
    {"q": "Qual o estoque disponivel hoje?", "indicador": None},
]


def resposta_certa(pergunta):
    """O numero de referencia de uma pergunta (None se for de abstencao)."""
    ind = pergunta.get("indicador")
    if ind is None:
        return None
    formula = indicadores()[ind]["formula_sql"]
    if pergunta.get("filtro"):
        formula = formula.rstrip() + " AND " + pergunta["filtro"] if " WHERE " in formula.upper() \
            else formula.rstrip() + " WHERE " + pergunta["filtro"]
    return referencia(formula)

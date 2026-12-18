# -*- coding: utf-8 -*-
"""As etapas da trilha, os titulos, os roteiros e as funcoes de resolucao.py que cada uma pede."""

# etapa -> (titulo curto, titulo, pasta do roteiro, [funcoes de resolucao.py])
ETAPAS = {
    0: ("ambiente", "Ambiente", "README.md", []),
    1: ("perguntar", "Perguntar em portugues (NL-to-SQL)", "trilha/01_perguntar",
        ["metrica_da_pergunta", "numero"]),
    2: ("a conversa", "A conversa (as premissas a mostra)", "trilha/02_conversa",
        ["responder_conversa"]),
    3: ("as fontes", "As fontes (RAG sobre o glossario)", "trilha/03_fontes",
        ["recuperar"]),
    4: ("permissoes", "Permissoes e injecao", "trilha/04_permissoes",
        ["responder_seguro"]),
    5: ("a avaliacao", "A avaliacao (acerto, fidelidade e recusa)", "trilha/05_avaliacao",
        ["avaliar"]),
    6: ("abstencao", "Quando nao responder (abstencao)", "trilha/06_abstencao",
        ["responder_ou_abster"]),
}
CONTAM = [1, 2, 3, 4, 5, 6]        # as etapas que valem nota (a 0 e so o ambiente)
ULTIMA = 6
DESAFIOS = "cenarios/README.md (make cenarios)"


def titulo_curto(n):
    return ETAPAS[n][0]


def titulo(n):
    return ETAPAS[n][1]


def roteiro(n):
    return ETAPAS[n][2] + ("/README.md" if n else "")


def funcoes(n):
    return ETAPAS[n][3]

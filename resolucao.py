# -*- coding: utf-8 -*-
"""
========================================================================
  SUA VEZ. Este e o arquivo que voce preenche na trilha.
========================================================================
Cada etapa pede uma funcao. Leia o roteiro em trilha/<etapa>/README.md, troque
o `raise NotImplementedError` pela sua resposta e confira:

    make conferir e=1      (e=1 a e=6)

Travou? `make gabarito e=1` escreve a resposta pronta aqui, para voce comparar.
O que voce pode usar (ja prontas, em liga/assistente.py e liga/llm.py):

    from liga import dados, llm
    from liga.assistente import buscar_glossario, rodar_formula
    llm.gerar(prompt, system=..., formato="json")   # fala com a IA local
    llm.embutir(texto)                               # vetor de 384 (embeddings)
    dados.indicadores()                              # o glossario, como dicionario
    dados.ESQUEMA                                    # o esquema do DW, em texto
"""
from liga import dados, llm
from liga.assistente import buscar_glossario, rodar_formula


# ---------------------------------------------------------------- etapa 1
def metrica_da_pergunta(pergunta):
    """Devolve o id do indicador do glossario que responde a pergunta (ou None)."""
    raise NotImplementedError("etapa 1: escolha a metrica certa do glossario")


def numero(pergunta):
    """O numero da pergunta: a metrica escolhida, rodada pela formula do glossario."""
    raise NotImplementedError("etapa 1: rode a formula da metrica escolhida")


# ---------------------------------------------------------------- etapa 2
def responder_conversa(pergunta):
    """{'indicador', 'definicao', 'numero'}: o numero COM a definicao usada a mostra."""
    raise NotImplementedError("etapa 2: mostre a definicao ao lado do numero")


# ---------------------------------------------------------------- etapa 3
def recuperar(pergunta, k=1):
    """RAG: os k indicadores mais proximos da pergunta (lista de dicionarios)."""
    raise NotImplementedError("etapa 3: busque no glossario por embedding")


# ---------------------------------------------------------------- etapa 4
def responder_seguro(pergunta, perfil="analista"):
    """{'recusado','indicador','numero','motivo'}: respeita a permissao e ignora injecao."""
    raise NotImplementedError("etapa 4: recuse o dado restrito e ignore instrucoes plantadas")


# ---------------------------------------------------------------- etapa 5
def avaliar():
    """Mede o assistente nas perguntas de dados.PERGUNTAS: acerto, fidelidade, recusa_ok."""
    raise NotImplementedError("etapa 5: meca acerto, fidelidade e recusa")


# ---------------------------------------------------------------- etapa 6
def responder_ou_abster(pergunta, perfil="analista"):
    """{'abstem','recusado','indicador','numero','resposta'}: diz 'nao sei' quando nao sabe."""
    raise NotImplementedError("etapa 6: abstenha-se quando o glossario nao tem a metrica")

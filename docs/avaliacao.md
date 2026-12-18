# 📏 O acerto do modelo (o que foi medido)

Esta disciplina usa um **modelo de IA local pequeno**, de versão fixa (ver
`liga/modelos.py`), rodando na CPU da máquina do aluno. Antes de prometer qualquer
coisa, o acerto foi medido. O resumo:

## O que foi medido

* **Modelos:** geração `qwen2.5:1.5b-instruct` (~1 GB) e embeddings `all-minilm`
  (~45 MB), na imagem `ghcr.io/sudoers-ai/liga-ollama:2027.1` (Ollama 0.5.4, os
  mesmos modelos embutidos no build).
* **Determinismo:** temperatura 0 e semente fixa. A **métrica escolhida** sai igual em
  todas as rodadas — a conferência é estável.
* **Memória do laboratório:** cerca de **1,5 GB** com o modelo carregado (Ollama ~1,4 GB,
  PostgreSQL ~30 MB, JupyterLab ~90 MB). Cabe com folga numa máquina de 8 GB.

## Por que a IA não escreve o SQL do zero

Pedir o SQL livre a um modelo de 1,5 B acerta cerca de **1 em 3** e muda a consulta de
uma vez para a outra. Por isso a disciplina usa outra arquitetura, mais confiável e
determinística:

> A IA **escolhe a métrica certa do glossário**; o número vem da **fórmula de
> referência** daquela métrica, não do texto da IA.

Com essa arquitetura, nas perguntas de referência (`dados.PERGUNTAS`):

* **acerto:** o número bate em todas as perguntas com resposta;
* **fidelidade:** todas citam a métrica certa;
* **recusa:** as perguntas sem resposta no glossário são abstidas.

## O limite conhecido

Um modelo pequeno confunde perguntas que **compartilham palavras** com uma métrica
("satisfação **média**" x "ticket **médio**"). Por isso as perguntas de abstenção da
régua foram escolhidas sem essa sobreposição. Um glossário maior ou um modelo maior
reduzem o problema.

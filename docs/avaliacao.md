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
* **Memória do laboratório:** cerca de **1,7 GB** com o modelo carregado (Ollama ~1,4 GB,
  PostgreSQL ~50 MB, JupyterLab até ~250 MB). Cabe numa máquina de 8 GB.

## Por que a IA não escreve o SQL do zero

Pedir o SQL livre a um modelo de 1,5 B erra na maioria das vezes: com três jeitos de
pedir, ele acertou de **0 a 2 das 6** perguntas com resposta, e muitas consultas nem
rodam (citam tabela que não existe). Por isso a disciplina usa outra arquitetura, mais
confiável e determinística:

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

## O seu prompt muda o resultado

Os números acima são com o prompt de referência, que não vem no curso. Com um prompt
seu, a pergunta sobre o futuro costuma virar "faturamento". Em 9 jeitos de escrever o
pedido:

* sem tratar o futuro, **nenhum** passou nas seis etapas;
* pedindo no mesmo JSON uma segunda chave, que classifica o pedido, e decidindo no
  código, passaram **7 de 9** (com duas redações dessa instrução).

Ver a dica da [etapa 1](../trilha/01_perguntar/README.md).

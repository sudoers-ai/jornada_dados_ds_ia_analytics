# ❓ Perguntas frequentes

**A IA local está lenta.** É esperado: o modelo roda na sua CPU. Cada pergunta leva
alguns segundos. A conferência de uma etapa faz várias perguntas, então pode levar
um minuto. Não é erro.

**`make instalar` demora na primeira vez.** São as imagens: cerca de 4,4 GB de
download (uns 9 GB em disco), já com o modelo de IA dentro. Em conexão lenta, demora.
Deixe terminar; ele não repete o que já baixou.

**A resposta da IA mudou de uma vez para a outra.** Para a trilha, o que conta não é
o texto: é a métrica escolhida e o número do glossário, que saem iguais (temperatura
0 e semente fixa). Ver [docs/avaliacao.md](./avaliacao.md).

**Porta ocupada.** Abra o `.env` e troque a porta por outra na faixa 9660-9679.

**Quero recomeçar do zero.** `make limpar` apaga o banco e os modelos. O seu
`resolucao.py` continua na pasta.

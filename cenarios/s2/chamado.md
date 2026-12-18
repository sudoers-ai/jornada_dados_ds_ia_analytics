# O Oráculo respondeu o que não sabia

**De:** Thalyra, da Diretoria

> Perguntei ao Oráculo a **previsão de vendas do ano que vem** e ele cravou um
> número com toda a confiança. Só que a Liga não tem essa métrica em lugar
> nenhum — ele inventou. Fui ver as respostas na view `chamados.oraculo`: para
> as perguntas que o glossário **não** cobre, ele devia dizer **"não sei"**, e
> não soltar um número. E, nas que cobre, o número tem de vir da fórmula do
> glossário. Faça o Oráculo se abster quando não há base, e responder certo
> quando há.

**Está resolvido quando:** as perguntas sem métrica no glossário recebem abstenção (valor nulo); as perguntas com métrica saem com o número de referência; e **nenhuma** resposta sai sem uma fonte real do glossário por trás.

## O que você recebeu

* a tabela `chamados.log_ia` (a métrica que a IA escolheu; nula quando não achou) e a view `chamados.oraculo`;
* o arquivo **`chamados/s2.sql`**, que cria as duas. Você corrige a view.

## Como resolver

1. Veja as respostas: `SELECT * FROM chamados.oraculo ORDER BY linha;`
2. Veja o que o glossário cobre: `SELECT id FROM glossario.indicador;`
3. Corrija a view em `chamados/s2.sql`: abstenha quando o indicador for nulo; senão, devolva a referência do glossário.
4. Recrie: `make sql f=chamados/s2.sql` e confira: `make conferir c=s2`

Não mexa no DW, no glossário nem no `log_ia`.

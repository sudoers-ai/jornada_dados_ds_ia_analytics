# O número veio sem a premissa, e era de outro recorte

**De:** Thalyra, da Diretoria

> Perguntei o **ticket médio** e o Oráculo soltou um número seco, sem dizer o que
> estava medindo. Fui conferir: ele dividiu pelo total de pedidos, incluindo
> cancelados e devolvidos — o glossário diz que o ticket médio é **só dos
> entregues**. E a "definição" que ele mostrou foi inventada por ele, não a do
> glossário. A resposta está na view `chamados.resposta`, com o indicador, a
> definição mostrada e o valor. Quero o número certo **e** a premissa à mostra.

**Está resolvido quando:** `chamados.resposta` traz o ticket médio só dos pedidos entregues e mostra a definição **exata** do glossário (não uma inventada).

## O que você recebeu

* a view `chamados.resposta`, que já está no banco;
* o arquivo **`chamados/p3.sql`**, que cria essa view.

## Como resolver

1. Veja a resposta de hoje: `SELECT * FROM chamados.resposta;`
2. Compare com a definição oficial: `SELECT definicao FROM glossario.indicador WHERE id = 'ticket_medio';`
3. Corrija o cálculo e traga a definição do glossário em `chamados/p3.sql`.
4. Recrie: `make sql f=chamados/p3.sql`
5. Confira: `make conferir c=p3`

Não mexa no DW nem no glossário: a premissa correta está no glossário; use-a.

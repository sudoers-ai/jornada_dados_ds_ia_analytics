# A IA gerou o ranking de estados com duas regras erradas

**De:** Eduardo, da Diretoria Comercial

> Pedi ao Oráculo um ranking de **faturamento por estado**, do maior para o
> menor. A consulta que ele gerou ficou na view `chamados.ranking_estado`, mas
> tem dois erros: o faturamento de cada estado está somando **todos** os pedidos
> (cancelado, devolvido, em rota), e não só os entregues como manda o glossário;
> e o número da posição está em ordem **alfabética** de estado, não por
> faturamento. Valide a consulta gerada e conserte as duas regras.

**Está resolvido quando:** o ranking tem uma linha por estado, o faturamento de cada estado soma só os pedidos entregues daquele estado, e a posição ordena do maior para o menor faturamento.

## O que você recebeu

* a view `chamados.ranking_estado`, que já está no banco;
* o arquivo **`chamados/s3.sql`**, que cria essa view.

## Como resolver

1. Veja o ranking de hoje: `SELECT * FROM chamados.ranking_estado ORDER BY posicao;`
2. Lembre a definição de faturamento: só pedidos `entregue`.
3. Corrija o filtro **e** a ordem da posição em `chamados/s3.sql`.
4. Recrie: `make sql f=chamados/s3.sql` e confira: `make conferir c=s3`

Não mexa no DW nem no glossário: o problema está na consulta que a IA gerou.

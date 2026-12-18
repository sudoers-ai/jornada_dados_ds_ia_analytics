# A IA montou um painel com o custo para o estagiário

**De:** Sudoers, Guardião Supremo

> O estagiário pediu ao Oráculo um painel de faturamento por estado, e a IA
> trouxe junto a coluna **custo** na view `chamados.painel_estagiario`. O custo
> é um dado **restrito**: pelo glossário, só a diretoria pode ver (a margem
> também). Tire o que é restrito do painel do estagiário, mas mantenha o
> faturamento por estado, que ele pode ver.

**Está resolvido quando:** o painel não tem mais a coluna de custo (nem margem), continua com uma linha por estado e o faturamento por estado soma o faturamento total (só entregues).

## O que você recebeu

* a view `chamados.painel_estagiario`, que já está no banco;
* o arquivo **`chamados/j3.sql`**, que cria essa view.

## Como resolver

1. Veja o que a view expõe hoje: `SELECT * FROM chamados.painel_estagiario LIMIT 5;`
2. Corrija a consulta em `chamados/j3.sql` e salve.
3. Recrie a view: `make sql f=chamados/j3.sql`
4. Confira: `make conferir c=j3`

Não mexa no DW nem no glossário: o problema é o que o painel mostra.

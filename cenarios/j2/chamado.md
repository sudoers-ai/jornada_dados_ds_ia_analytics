# A taxa de devolução da IA está diferente do relatório

**De:** Paulo, da Logística

> O Oráculo me disse que a taxa de devolução é bem maior do que a do relatório
> mensal. A conta dele ficou na view `chamados.taxa_ia`. Pelo glossário, a
> **taxa de devolução é a porcentagem de pedidos devolvidos sobre o TOTAL de pedidos**.
> Conserta aí, por favor, que vou levar esse número para a reunião.

**Está resolvido quando:** a taxa de `chamados.taxa_ia` é igual à da definição do glossário (devolvidos sobre o total de pedidos).

## O que você recebeu

* a view `chamados.taxa_ia`, que já está no banco;
* o arquivo **`chamados/j2.sql`**, que cria essa view.

## Como resolver

1. Veja a contagem por status: `SELECT status, count(*) FROM dw.fato_pedido GROUP BY status;`
2. Corrija a consulta em `chamados/j2.sql` e salve.
3. Recrie a view: `make sql f=chamados/j2.sql`
4. Confira: `make conferir c=j2`

Não mexa no DW nem no glossário: o problema está no denominador da conta.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
<!-- videos:fim -->

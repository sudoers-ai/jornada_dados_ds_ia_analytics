# A IA deu um faturamento diferente do painel

**De:** Thalyra, da Diretoria

> Perguntei ao Oráculo (nossa IA) "qual foi o faturamento?" e ele respondeu um
> número bem maior do que o do painel oficial. A consulta que ele gerou ficou
> salva na view `chamados.resposta_ia`. O painel segue a definição do glossário:
> **faturamento é só o dos pedidos entregues**. Pedido cancelado, devolvido ou
> ainda em rota não entra. Faça o número do Oráculo bater com o do painel.

**Está resolvido quando:** o faturamento de `chamados.resposta_ia` é igual ao da definição do glossário (apenas pedidos entregues).

## O que você recebeu

* a view `chamados.resposta_ia`, que já está no banco;
* o arquivo **`chamados/j1.sql`**, que cria essa view. É nele que você trabalha (no JupyterLab: pasta `chamados`).

## Como resolver

1. Veja a diferença (`make psql` ou numa célula):
   `SELECT status, SUM(valor) FROM dw.fato_pedido GROUP BY status ORDER BY status;`
2. Corrija a consulta em `chamados/j1.sql` e salve.
3. Recrie a view: `make sql f=chamados/j1.sql`
4. Confira: `make conferir c=j1`

Não mexa no DW nem no glossário: o problema está na consulta que a IA gerou.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
<!-- videos:fim -->

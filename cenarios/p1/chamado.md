# A IA respondeu com a definição de outra métrica

**De:** Thalyra, da Diretoria

> Pedi ao Oráculo "quanto a Liga faturou?" e ele respondeu um número, mas na
> ficha de resposta a **fonte citada** era **margem**, não faturamento — e o
> número era o da margem. A busca das fontes (o RAG) pescou o indicador errado:
> os dois falam de dinheiro, e o modelo pequeno confundiu. A resposta ficou na
> view `chamados.resposta_ia`, com duas colunas: o indicador citado e o valor.
> Faça a resposta citar e calcular o **faturamento** do glossário.

**Está resolvido quando:** `chamados.resposta_ia` cita o indicador `faturamento` e o valor bate com a definição de faturamento do glossário (só pedidos entregues).

## O que você recebeu

* a view `chamados.resposta_ia`, que já está no banco;
* o arquivo **`chamados/p1.sql`**, que cria essa view. É nele que você trabalha.

## Como resolver

1. Veja o que a view diz hoje: `SELECT * FROM chamados.resposta_ia;`
2. Compare a definição de cada indicador: `SELECT id, definicao FROM glossario.indicador WHERE id IN ('faturamento','margem');`
3. Corrija a consulta em `chamados/p1.sql` (a fonte citada **e** o cálculo) e salve.
4. Recrie a view: `make sql f=chamados/p1.sql`
5. Confira: `make conferir c=p1`

Não mexa no DW nem no glossário: o problema é o indicador que a IA escolheu.

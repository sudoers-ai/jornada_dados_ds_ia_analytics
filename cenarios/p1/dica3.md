**Dica 3: como resolver.** Em `chamados/p1.sql`, troque a fonte citada para `'faturamento'` **e** o cálculo para a fórmula de faturamento do glossário:

```sql
CREATE VIEW chamados.resposta_ia AS
SELECT 'faturamento'::text AS indicador,
       (SELECT COALESCE(SUM(valor),0) FROM dw.fato_pedido WHERE status = 'entregue') AS valor;
```

Depois: `make sql f=chamados/p1.sql` e `make conferir c=p1`.

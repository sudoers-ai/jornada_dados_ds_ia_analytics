**Dica 3: como resolver.** Filtre por `status = 'entregue'` no cálculo e traga a definição do próprio glossário:

```sql
CREATE VIEW chamados.resposta AS
SELECT 'ticket_medio'::text AS indicador,
       (SELECT definicao FROM glossario.indicador WHERE id = 'ticket_medio') AS definicao,
       (SELECT ROUND(SUM(valor)/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido WHERE status = 'entregue') AS valor;
```

Depois: `make sql f=chamados/p3.sql` e `make conferir c=p3`.

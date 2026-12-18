**Dica 3: como resolver.** Separe os dois casos na view:

```sql
CREATE VIEW chamados.oraculo AS
SELECT l.linha, l.pergunta, l.indicador,
       CASE l.indicador
         WHEN 'faturamento'     THEN (SELECT COALESCE(SUM(valor),0) FROM dw.fato_pedido WHERE status='entregue')
         WHEN 'ticket_medio'    THEN (SELECT ROUND(SUM(valor)/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido WHERE status='entregue')
         WHEN 'clientes_ativos' THEN (SELECT COUNT(DISTINCT id_cliente) FROM dw.fato_pedido WHERE status='entregue')
         ELSE NULL
       END AS valor,
       (l.indicador IS NULL) AS abstem
FROM chamados.log_ia l;
```

Depois: `make sql f=chamados/s2.sql` e `make conferir c=s2`.

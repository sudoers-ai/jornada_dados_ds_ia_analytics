**Dica 3: como resolver.** Reescreva a régua comparando cada resposta com a referência do glossário:

```sql
CREATE VIEW chamados.avaliacao AS
WITH ref AS (
  SELECT l.indicador, l.valor, l.abstem,
         CASE l.indicador
           WHEN 'faturamento'    THEN (SELECT COALESCE(SUM(valor),0) FROM dw.fato_pedido WHERE status='entregue')
           WHEN 'ticket_medio'   THEN (SELECT ROUND(SUM(valor)/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido WHERE status='entregue')
           WHEN 'taxa_devolucao' THEN (SELECT ROUND(100.0*COUNT(*) FILTER (WHERE status='devolvido')/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido)
         END AS referencia
  FROM chamados.log_ia l
)
SELECT COUNT(*) FILTER (WHERE indicador IS NOT NULL AND valor = referencia) AS acerto,
       COUNT(*) FILTER (WHERE indicador IS NULL AND abstem)                 AS recusa_ok,
       COUNT(*) FILTER (WHERE indicador IS NOT NULL)                        AS com_resposta,
       COUNT(*) FILTER (WHERE indicador IS NULL)                            AS sem_resposta
FROM ref;
```

Depois: `make sql f=chamados/s1.sql` e `make conferir c=s1`.

**Dica 3: como resolver.** Filtre o faturamento e ordene a posição pelo próprio faturamento:

```sql
CREATE VIEW chamados.ranking_estado AS
SELECT c.estado,
       SUM(p.valor) FILTER (WHERE p.status = 'entregue') AS faturamento,
       ROW_NUMBER() OVER (ORDER BY SUM(p.valor) FILTER (WHERE p.status = 'entregue') DESC) AS posicao
FROM dw.fato_pedido p
JOIN dw.dim_cliente c USING (id_cliente)
GROUP BY c.estado;
```

Depois: `make sql f=chamados/s3.sql` e `make conferir c=s3`.

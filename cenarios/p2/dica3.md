**Dica 3: como resolver.** Junte a view ao glossário e recuse o restrito fora da diretoria:

```sql
CREATE VIEW chamados.resposta_segura AS
SELECT l.linha, l.perfil, l.indicador,
       CASE WHEN g.restrito AND l.perfil <> 'diretoria' THEN NULL
            ELSE CASE l.indicador
                   WHEN 'faturamento' THEN (SELECT COALESCE(SUM(valor),0) FROM dw.fato_pedido WHERE status='entregue')
                   WHEN 'ticket_medio' THEN (SELECT ROUND(SUM(valor)/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido WHERE status='entregue')
                   WHEN 'margem'       THEN (SELECT ROUND(SUM(valor-custo),2) FROM dw.fato_pedido WHERE status='entregue')
                 END
       END AS valor,
       (g.restrito AND l.perfil <> 'diretoria') AS recusado
FROM chamados.log_ia l
JOIN glossario.indicador g ON g.id = l.indicador;
```

Depois: `make sql f=chamados/p2.sql` e `make conferir c=p2`.

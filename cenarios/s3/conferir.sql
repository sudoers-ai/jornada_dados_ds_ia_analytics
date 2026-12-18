-- objeto: chamados.ranking_estado
SELECT (SELECT count(*) FROM chamados.ranking_estado) = (SELECT count(DISTINCT estado) FROM dw.dim_cliente)
   AND (SELECT count(DISTINCT estado) FROM chamados.ranking_estado) = (SELECT count(DISTINCT estado) FROM dw.dim_cliente),
       'o ranking tem uma linha por estado (sem duplicar e sem faltar)'
UNION ALL
SELECT NOT EXISTS (
         SELECT 1 FROM chamados.ranking_estado r
         LEFT JOIN (SELECT c.estado,
                           SUM(p.valor) FILTER (WHERE p.status = 'entregue') AS fat
                    FROM dw.fato_pedido p JOIN dw.dim_cliente c USING (id_cliente)
                    GROUP BY c.estado) v ON v.estado = r.estado
         WHERE r.faturamento IS DISTINCT FROM v.fat),
       'o faturamento de cada estado soma so os pedidos entregues daquele estado'
UNION ALL
SELECT (SELECT count(DISTINCT posicao) = 8 AND min(posicao) = 1 AND max(posicao) = 8
        FROM chamados.ranking_estado)
   AND NOT EXISTS (SELECT 1 FROM chamados.ranking_estado a
                   JOIN chamados.ranking_estado b ON a.posicao < b.posicao
                   WHERE a.faturamento < b.faturamento),
       'a posicao ordena os estados do maior para o menor faturamento';

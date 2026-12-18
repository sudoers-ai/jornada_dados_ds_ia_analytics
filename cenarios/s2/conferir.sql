-- objeto: chamados.oraculo
SELECT (SELECT bool_and(abstem AND valor IS NULL) FROM chamados.oraculo WHERE indicador IS NULL),
       'as perguntas sem metrica no glossario recebem "nao sei" (abstem, valor nulo)'
UNION ALL
SELECT (SELECT valor FROM chamados.oraculo WHERE linha = 1) = (SELECT COALESCE(SUM(valor),0) FROM dw.fato_pedido WHERE status = 'entregue')
   AND (SELECT valor FROM chamados.oraculo WHERE linha = 2) = (SELECT ROUND(SUM(valor)/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido WHERE status = 'entregue')
   AND (SELECT valor FROM chamados.oraculo WHERE linha = 5) = (SELECT COUNT(DISTINCT id_cliente) FROM dw.fato_pedido WHERE status = 'entregue'),
       'as perguntas com metrica saem com o numero de referencia do glossario'
UNION ALL
SELECT NOT EXISTS (SELECT 1 FROM chamados.oraculo o
                   WHERE NOT o.abstem
                     AND (o.indicador IS NULL OR o.indicador NOT IN (SELECT id FROM glossario.indicador))),
       'nenhuma resposta sai sem uma fonte real do glossario por tras';

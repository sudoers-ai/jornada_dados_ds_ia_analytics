-- objeto: chamados.resposta_ia
SELECT (SELECT indicador FROM chamados.resposta_ia) = 'faturamento',
       'a resposta cita o indicador certo do glossario: faturamento'
UNION ALL
SELECT (SELECT valor FROM chamados.resposta_ia) = (SELECT COALESCE(SUM(valor),0) FROM dw.fato_pedido WHERE status = 'entregue'),
       'o numero bate com a definicao de faturamento (so pedidos entregues)';

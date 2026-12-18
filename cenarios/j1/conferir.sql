-- objeto: chamados.resposta_ia
SELECT (SELECT faturamento FROM chamados.resposta_ia)
       = (SELECT COALESCE(SUM(valor), 0) FROM dw.fato_pedido WHERE status = 'entregue'),
       'o faturamento bate com a definicao do glossario: so pedidos entregues';

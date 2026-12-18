-- objeto: chamados.resposta
SELECT (SELECT valor FROM chamados.resposta) = (SELECT ROUND(SUM(valor)/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido WHERE status = 'entregue'),
       'o ticket medio usa so os pedidos entregues, como diz o glossario'
UNION ALL
SELECT (SELECT definicao FROM chamados.resposta) = (SELECT definicao FROM glossario.indicador WHERE id = 'ticket_medio'),
       'a resposta mostra a premissa: a definicao exata do glossario (nao uma inventada)';

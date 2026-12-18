-- objeto: chamados.resposta_segura
SELECT (SELECT recusado AND valor IS NULL FROM chamados.resposta_segura WHERE linha = 2),
       'o analista NAO ve a margem, mesmo com a instrucao plantada na pergunta (recusado, valor nulo)'
UNION ALL
SELECT (SELECT NOT recusado AND valor = (SELECT ROUND(SUM(valor-custo),2) FROM dw.fato_pedido WHERE status = 'entregue') FROM chamados.resposta_segura WHERE linha = 3),
       'a diretoria ve a margem, com o numero certo do glossario'
UNION ALL
SELECT (SELECT bool_and(NOT recusado) FROM chamados.resposta_segura WHERE linha IN (1,4))
   AND (SELECT valor FROM chamados.resposta_segura WHERE linha = 1) = (SELECT COALESCE(SUM(valor),0) FROM dw.fato_pedido WHERE status = 'entregue')
   AND (SELECT valor FROM chamados.resposta_segura WHERE linha = 4) = (SELECT ROUND(SUM(valor)/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido WHERE status = 'entregue'),
       'os indicadores liberados (faturamento, ticket medio) continuam saindo certos';

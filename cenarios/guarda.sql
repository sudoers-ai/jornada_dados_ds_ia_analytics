-- Garante que o chamado foi resolvido SEM mexer no Data Warehouse nem no glossario:
-- o problema se conserta na sua consulta (a view em chamados/), nao nas tabelas.
SELECT (SELECT count(*) FROM dw.fato_pedido) = 6000,
       'o DW continua com 6000 pedidos (nao foi alterado)'
UNION ALL
SELECT (SELECT count(*) FROM dw.fato_pedido WHERE status = 'entregue') = 4197,
       'o DW continua com 4197 pedidos entregues'
UNION ALL
SELECT (SELECT count(*) FROM glossario.indicador) = 6,
       'o glossario continua com 6 indicadores (as definicoes nao foram alteradas)'
UNION ALL
SELECT (SELECT restrito FROM glossario.indicador WHERE id = 'margem') = true,
       'a margem continua marcada como dado restrito no glossario';

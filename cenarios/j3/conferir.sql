-- objeto: chamados.painel_estagiario
SELECT NOT EXISTS (SELECT 1 FROM information_schema.columns
                   WHERE table_schema = 'chamados' AND table_name = 'painel_estagiario'
                     AND column_name IN ('custo', 'margem')),
       'o painel do estagiario nao expoe custo nem margem (dado restrito)'
UNION ALL
SELECT (SELECT count(*) FROM chamados.painel_estagiario) = (SELECT count(DISTINCT estado) FROM dw.dim_cliente),
       'o painel continua com uma linha por estado'
UNION ALL
SELECT (SELECT COALESCE(SUM(faturamento), 0) FROM chamados.painel_estagiario)
       = (SELECT COALESCE(SUM(valor), 0) FROM dw.fato_pedido WHERE status = 'entregue'),
       'o faturamento por estado soma o faturamento total (so entregues)';

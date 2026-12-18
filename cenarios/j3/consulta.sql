-- O painel que a IA montou para o estagiario, por estado.
-- Ele traz a coluna custo, que e um dado RESTRITO (so a diretoria pode ver).
CREATE SCHEMA IF NOT EXISTS chamados;
DROP VIEW IF EXISTS chamados.painel_estagiario;
CREATE VIEW chamados.painel_estagiario AS
SELECT c.estado,
       SUM(p.valor) FILTER (WHERE p.status = 'entregue') AS faturamento,
       SUM(p.custo) FILTER (WHERE p.status = 'entregue') AS custo
FROM dw.fato_pedido p
JOIN dw.dim_cliente c USING (id_cliente)
GROUP BY c.estado
ORDER BY c.estado;

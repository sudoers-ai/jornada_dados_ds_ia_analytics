-- O ranking de faturamento por estado que a IA gerou. Dois erros na consulta:
-- 1) o faturamento soma TODO status (deveria ser so 'entregue', como o glossario);
-- 2) a posicao esta em ordem alfabetica do estado, nao por faturamento.
CREATE SCHEMA IF NOT EXISTS chamados;
DROP VIEW IF EXISTS chamados.ranking_estado;
CREATE VIEW chamados.ranking_estado AS
SELECT c.estado,
       SUM(p.valor) AS faturamento,
       ROW_NUMBER() OVER (ORDER BY c.estado) AS posicao
FROM dw.fato_pedido p
JOIN dw.dim_cliente c USING (id_cliente)
GROUP BY c.estado;

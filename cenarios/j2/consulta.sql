-- A consulta da IA para "qual a taxa de devolucao?".
-- Ela divide os devolvidos pelos ENTREGUES, e nao pelo total de pedidos.
CREATE SCHEMA IF NOT EXISTS chamados;
DROP VIEW IF EXISTS chamados.taxa_ia;
CREATE VIEW chamados.taxa_ia AS
SELECT ROUND(100.0 * count(*) FILTER (WHERE status = 'devolvido')
             / NULLIF(count(*) FILTER (WHERE status = 'entregue'), 0), 2) AS taxa_devolucao
FROM dw.fato_pedido;

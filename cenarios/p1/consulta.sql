-- A resposta que o Oraculo gerou para "quanto a Liga faturou?".
-- O RAG pescou o indicador ERRADO: citou 'margem' e devolveu o numero da margem.
CREATE SCHEMA IF NOT EXISTS chamados;
DROP VIEW IF EXISTS chamados.resposta_ia;
CREATE VIEW chamados.resposta_ia AS
SELECT 'margem'::text AS indicador,
       (SELECT ROUND(SUM(valor-custo),2) FROM dw.fato_pedido WHERE status = 'entregue') AS valor;

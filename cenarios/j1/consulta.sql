-- A consulta que a IA gerou para responder "qual foi o faturamento?".
-- Ela soma TODO o valor, inclusive cancelados, devolvidos e em rota.
CREATE SCHEMA IF NOT EXISTS chamados;
DROP VIEW IF EXISTS chamados.resposta_ia;
CREATE VIEW chamados.resposta_ia AS
SELECT SUM(valor) AS faturamento
FROM dw.fato_pedido;

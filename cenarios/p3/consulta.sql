-- A resposta do Oraculo para "qual o ticket medio?". Dois problemas:
-- 1) dividiu pelo TOTAL de pedidos (nao so os entregues, como diz o glossario);
-- 2) mostrou uma definicao INVENTADA, nao a premissa real do glossario.
CREATE SCHEMA IF NOT EXISTS chamados;
DROP VIEW IF EXISTS chamados.resposta;
CREATE VIEW chamados.resposta AS
SELECT 'ticket_medio'::text AS indicador,
       'Valor total dividido pela quantidade de pedidos.'::text AS definicao,
       (SELECT ROUND(SUM(valor)/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido) AS valor;

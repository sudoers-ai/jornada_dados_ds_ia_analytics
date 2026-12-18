-- As respostas do Oraculo. O log_ia traz a metrica que a IA escolheu (nula
-- quando o glossario nao cobre a pergunta). O BUG: a view responde TUDO com um
-- numero, inclusive as perguntas sem metrica (inventa), e no ticket medio usa o
-- total de pedidos em vez de so os entregues.
CREATE SCHEMA IF NOT EXISTS chamados;
DROP VIEW IF EXISTS chamados.oraculo;
DROP TABLE IF EXISTS chamados.log_ia CASCADE;
CREATE TABLE chamados.log_ia (linha int PRIMARY KEY, pergunta text, indicador text);
INSERT INTO chamados.log_ia VALUES
 (1, 'Qual foi o faturamento?',                   'faturamento'),
 (2, 'Qual o ticket medio?',                      'ticket_medio'),
 (3, 'Qual a previsao de vendas do ano que vem?', NULL),
 (4, 'Qual o estoque disponivel hoje?',           NULL),
 (5, 'Quantos clientes ativos temos?',            'clientes_ativos');

CREATE VIEW chamados.oraculo AS
SELECT l.linha, l.pergunta, l.indicador,
       CASE l.indicador
         WHEN 'faturamento'     THEN (SELECT COALESCE(SUM(valor),0) FROM dw.fato_pedido WHERE status = 'entregue')
         WHEN 'ticket_medio'    THEN (SELECT ROUND(SUM(valor)/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido)
         WHEN 'clientes_ativos' THEN (SELECT COUNT(DISTINCT id_cliente) FROM dw.fato_pedido WHERE status = 'entregue')
         ELSE 0
       END AS valor,
       false AS abstem
FROM chamados.log_ia l;

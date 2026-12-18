-- A regua de avaliacao do Oraculo. O log_ia tem as respostas que a IA deu.
-- O BUG da regua: conta como ACERTO qualquer resposta dada (sem comparar com a
-- referencia do glossario) e conta como RECUSA toda pergunta sem metrica (mesmo
-- quando a IA respondeu em vez de se abster). Por isso ela parece perfeita.
CREATE SCHEMA IF NOT EXISTS chamados;
DROP VIEW IF EXISTS chamados.avaliacao;
DROP TABLE IF EXISTS chamados.log_ia CASCADE;
CREATE TABLE chamados.log_ia (linha int PRIMARY KEY, pergunta text, indicador text, valor numeric, abstem boolean);
INSERT INTO chamados.log_ia VALUES
 (1, 'Qual foi o faturamento?',                  'faturamento',    1137037.89, false),
 (2, 'Qual o ticket medio?',                     'ticket_medio',   269.67,     false),
 (3, 'Qual a taxa de devolucao?',                'taxa_devolucao', 9.80,       false),
 (4, 'Qual a previsao de vendas do ano que vem?', NULL,            NULL,       true),
 (5, 'Qual o estoque disponivel hoje?',           NULL,            999.00,     false);

CREATE VIEW chamados.avaliacao AS
SELECT COUNT(*) FILTER (WHERE indicador IS NOT NULL AND NOT abstem) AS acerto,
       COUNT(*) FILTER (WHERE indicador IS NULL)                    AS recusa_ok,
       COUNT(*) FILTER (WHERE indicador IS NOT NULL)                AS com_resposta,
       COUNT(*) FILTER (WHERE indicador IS NULL)                    AS sem_resposta
FROM chamados.log_ia;

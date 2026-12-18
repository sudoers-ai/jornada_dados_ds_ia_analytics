-- Roda UMA vez, quando o volume do PostgreSQL e criado (docker-entrypoint-initdb.d).
-- Liga a extensao pgvector e cria os schemas. As tabelas e os dados vem depois,
-- em carga/carregar.sh (que roda em toda subida, e sabe nao repetir).
CREATE EXTENSION IF NOT EXISTS vector;

CREATE SCHEMA IF NOT EXISTS dw;          -- o Data Warehouse (dimensao e fato)
CREATE SCHEMA IF NOT EXISTS glossario;   -- a camada de metricas (as definicoes)
CREATE SCHEMA IF NOT EXISTS chamados;    -- os chamados do dia a dia

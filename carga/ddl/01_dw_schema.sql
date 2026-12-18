-- O Data Warehouse da Liga Sudoers (recorte para analytics). Pequeno e de proposito:
-- cabe numa maquina de 8 GB e todo numero sai igual em qualquer lugar.
CREATE EXTENSION IF NOT EXISTS vector;
CREATE SCHEMA IF NOT EXISTS dw;
CREATE SCHEMA IF NOT EXISTS glossario;

DROP TABLE IF EXISTS dw.fato_pedido CASCADE;
DROP TABLE IF EXISTS dw.dim_cliente CASCADE;

CREATE TABLE dw.dim_cliente (
    id_cliente   int PRIMARY KEY,
    nome         text NOT NULL,
    estado       text NOT NULL,       -- UF: SP, RJ, MG, RS, BA, PR, SC, PE
    segmento     text NOT NULL,       -- 'varejo' ou 'atacado'
    desde        date NOT NULL
);

CREATE TABLE dw.fato_pedido (
    id_pedido    int PRIMARY KEY,
    id_cliente   int NOT NULL REFERENCES dw.dim_cliente(id_cliente),
    data         date NOT NULL,
    canal        text NOT NULL,       -- 'app', 'site', 'loja'
    status       text NOT NULL,       -- 'entregue','em_rota','cancelado','devolvido'
    valor        numeric(10,2) NOT NULL,   -- valor pago pelo cliente
    custo        numeric(10,2) NOT NULL    -- custo interno (DADO RESTRITO: so diretoria)
);
CREATE INDEX ix_fato_pedido_data ON dw.fato_pedido(data);
CREATE INDEX ix_fato_pedido_cliente ON dw.fato_pedido(id_cliente);

-- Marcador do momento da Liga a que este DW pertence (capitulo 2, padrao).
-- Preenchido por carga/carregar.sh a partir de liga.versao; conferido pelo
-- make conferir-momento (a protecao de quem esta no meio do curso).
DROP TABLE IF EXISTS dw.momento CASCADE;
CREATE TABLE dw.momento (momento text NOT NULL);

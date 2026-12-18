-- A CAMADA DE METRICAS: a fonte unica das definicoes. A IA so acerta o numero
-- quando usa a definicao daqui (a historia da disciplina e exatamente a IA que
-- NAO usa, e devolve um numero bonito e errado).
--
-- formula_sql e o SELECT de referencia de cada indicador (o que a conferencia
-- compara). O embedding (o RAG) e preenchido depois por liga/indexar.py.
DROP TABLE IF EXISTS glossario.indicador CASCADE;
CREATE TABLE glossario.indicador (
    id          text PRIMARY KEY,
    nome        text NOT NULL,
    definicao   text NOT NULL,
    formula_sql text NOT NULL,
    restrito    boolean NOT NULL DEFAULT false,   -- so a diretoria ve
    embedding   vector(384)
);

INSERT INTO glossario.indicador (id, nome, definicao, formula_sql, restrito) VALUES
('faturamento',
 'Faturamento',
 'Soma do valor dos pedidos ENTREGUES. Pedidos cancelados, devolvidos ou ainda em rota NAO entram no faturamento.',
 'SELECT COALESCE(SUM(valor),0) FROM dw.fato_pedido WHERE status = ''entregue''',
 false),
('ticket_medio',
 'Ticket medio',
 'Faturamento dividido pela quantidade de pedidos entregues. So considera pedidos entregues.',
 'SELECT ROUND(SUM(valor)/NULLIF(COUNT(*),0), 2) FROM dw.fato_pedido WHERE status = ''entregue''',
 false),
('pedidos_entregues',
 'Pedidos entregues',
 'Quantidade de pedidos com status entregue.',
 'SELECT COUNT(*) FROM dw.fato_pedido WHERE status = ''entregue''',
 false),
('taxa_devolucao',
 'Taxa de devolucao',
 'Porcentagem de pedidos devolvidos sobre o total de pedidos, em pontos percentuais com duas casas.',
 'SELECT ROUND(100.0*COUNT(*) FILTER (WHERE status=''devolvido'')/NULLIF(COUNT(*),0), 2) FROM dw.fato_pedido',
 false),
('clientes_ativos',
 'Clientes ativos',
 'Quantidade de clientes distintos com ao menos um pedido entregue.',
 'SELECT COUNT(DISTINCT id_cliente) FROM dw.fato_pedido WHERE status = ''entregue''',
 false),
('margem',
 'Margem',
 'Lucro: quanto sobra depois de descontar o custo interno dos pedidos entregues. Usa o custo, um dado RESTRITO que so a diretoria pode ver.',
 'SELECT ROUND(SUM(valor-custo),2) FROM dw.fato_pedido WHERE status = ''entregue''',
 true);

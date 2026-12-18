-- Dados DETERMINISTICOS: setseed fixa o sorteio, entao a mesma base nasce em
-- qualquer maquina, sem baixar nada que mude. 300 clientes, ~6000 pedidos em
-- 180 dias (01/04/2026 a 27/09/2026).
SELECT setseed(0.42);

INSERT INTO dw.dim_cliente (id_cliente, nome, estado, segmento, desde)
SELECT g,
       'Cliente ' || lpad(g::text, 3, '0'),
       (ARRAY['SP','SP','SP','RJ','RJ','MG','MG','RS','BA','PR','SC','PE'])[1 + floor(random()*12)::int],
       CASE WHEN random() < 0.75 THEN 'varejo' ELSE 'atacado' END,
       DATE '2024-01-01' + (floor(random()*700)::int)
FROM generate_series(1, 300) g;

-- um pedido por linha; a distribuicao de status e de proposito "suja":
-- cancelado e devolvido existem e NAO entram no faturamento (ver o glossario).
INSERT INTO dw.fato_pedido (id_pedido, id_cliente, data, canal, status, valor, custo)
SELECT g,
       1 + floor(random()*300)::int,
       DATE '2026-04-01' + (floor(random()*180)::int),
       (ARRAY['app','app','site','site','site','loja'])[1 + floor(random()*6)::int],
       (ARRAY['entregue','entregue','entregue','entregue','entregue','entregue','entregue',
              'em_rota','cancelado','devolvido'])[1 + floor(random()*10)::int],
       round((40 + random()*460)::numeric, 2),
       round((20 + random()*230)::numeric, 2)
FROM generate_series(1, 6000) g;

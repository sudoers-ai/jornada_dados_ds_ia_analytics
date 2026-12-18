-- objeto: chamados.taxa_ia
SELECT (SELECT taxa_devolucao FROM chamados.taxa_ia)
       = (SELECT ROUND(100.0 * count(*) FILTER (WHERE status = 'devolvido') / NULLIF(count(*), 0), 2)
          FROM dw.fato_pedido),
       'a taxa usa o TOTAL de pedidos no denominador, como diz o glossario';

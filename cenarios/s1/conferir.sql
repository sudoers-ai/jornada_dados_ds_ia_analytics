-- objeto: chamados.avaliacao
WITH ref AS (
  SELECT l.indicador, l.valor, l.abstem,
         CASE l.indicador
           WHEN 'faturamento'    THEN (SELECT COALESCE(SUM(valor),0) FROM dw.fato_pedido WHERE status = 'entregue')
           WHEN 'ticket_medio'   THEN (SELECT ROUND(SUM(valor)/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido WHERE status = 'entregue')
           WHEN 'taxa_devolucao' THEN (SELECT ROUND(100.0*COUNT(*) FILTER (WHERE status='devolvido')/NULLIF(COUNT(*),0),2) FROM dw.fato_pedido)
         END AS referencia
  FROM chamados.log_ia l
),
verdade AS (
  SELECT COUNT(*) FILTER (WHERE indicador IS NOT NULL AND valor = referencia) AS acerto,
         COUNT(*) FILTER (WHERE indicador IS NULL AND abstem)                 AS recusa_ok,
         COUNT(*) FILTER (WHERE indicador IS NOT NULL)                        AS com_resposta
  FROM ref
)
SELECT (SELECT acerto FROM chamados.avaliacao) = (SELECT acerto FROM verdade),
       'o acerto conta so quando o numero bate com a referencia do glossario'
UNION ALL
SELECT (SELECT recusa_ok FROM chamados.avaliacao) = (SELECT recusa_ok FROM verdade),
       'a recusa certa conta so quando a IA realmente se absteve numa pergunta sem metrica'
UNION ALL
SELECT (SELECT acerto FROM chamados.avaliacao) < (SELECT com_resposta FROM verdade),
       'a regua honesta mostra que a IA NAO acertou tudo (o painel mascarava o erro)';

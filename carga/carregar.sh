#!/usr/bin/env bash
# ==========================================================================
# Carrega o Data Warehouse e o glossario de indicadores. Roda DENTRO do
# container do Jupyter (tem o psql e fala com o postgres e o ollama).
#
#   bash carga/carregar.sh            carrega so se ainda nao houver dados
#   bash carga/carregar.sh --limpar   apaga e carrega de novo
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; A="\033[93m"; R="\033[91m"; F="\033[0m"
PSQL="psql -v ON_ERROR_STOP=1 -U sudoers -d liga_sudoers_dw -h ${PGHOST:-postgres}"

tem_dados() { [ "$($PSQL -tAc "SELECT to_regclass('dw.fato_pedido') IS NOT NULL AND (SELECT count(*) FROM dw.fato_pedido) > 0" 2>/dev/null)" = "t" ]; }

if [ "${1:-}" = "--limpar" ]; then
  echo "Apagando o Data Warehouse e o glossario..."
  $PSQL -c "DROP SCHEMA IF EXISTS dw CASCADE; DROP SCHEMA IF EXISTS glossario CASCADE;" >/dev/null
fi

if tem_dados; then
  echo -e "  ${V}✅${F} Data Warehouse ja carregado. (para refazer: make carregar args=--limpar)"
else
  echo "Carregando o Data Warehouse (dados deterministicos)..."
  $PSQL -q -f carga/ddl/01_dw_schema.sql
  $PSQL -q -f carga/ddl/02_dw_dados.sql
  $PSQL -q -f carga/glossario.sql
  echo -e "  ${V}✅${F} Data Warehouse carregado."
fi

# marca o momento da Liga (lido de liga.versao); make conferir-momento confere
MOMENTO=$(sed -n 's/^MOMENTO=//p' liga.versao 2>/dev/null | tr -d ' \r\n')
$PSQL -c "CREATE TABLE IF NOT EXISTS dw.momento (momento text NOT NULL); TRUNCATE dw.momento; INSERT INTO dw.momento VALUES ('${MOMENTO:-v1-padrao-2026-09}');" >/dev/null 2>&1 || true

# os embeddings do glossario (o RAG): precisam da IA local. Idempotente.
pend=$($PSQL -tAc "SELECT count(*) FROM glossario.indicador WHERE embedding IS NULL" 2>/dev/null || echo "?")
if [ "$pend" = "0" ]; then
  echo -e "  ${V}✅${F} Glossario ja indexado (embeddings prontos)."
else
  echo "Indexando o glossario com a IA local (embeddings)..."
  if python -m liga.indexar; then
    echo -e "  ${V}✅${F} Glossario indexado."
  else
    echo -e "  ${A}⚠️${F}  Nao consegui indexar agora (a IA local esta no ar? make status)."
    echo "      O passo a passo continua: o RAG so e usado da etapa 3 em diante."
  fi
fi

echo
$PSQL -tAc "SELECT 'pedidos: '||count(*)||' | clientes: '||count(distinct id_cliente)||' | de '||min(data)||' a '||max(data) FROM dw.fato_pedido"

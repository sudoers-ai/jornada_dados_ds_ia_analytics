#!/usr/bin/env bash
# Baixa os modelos de IA (versao fixa em liga/modelos.py) para dentro do Ollama.
# Idempotente: so baixa o que falta. Grava o digest em saida/modelos.txt.
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; A="\033[93m"; R="\033[91m"; F="\033[0m"
modelos=$(docker compose exec -T jupyter python -c "from liga import modelos; print(' '.join(modelos.TODOS))" 2>/dev/null)
if [ -z "$modelos" ]; then echo -e "  ${A}⚠️${F}  não li a lista de modelos."; exit 1; fi
tem=$(docker compose exec -T ollama ollama list 2>/dev/null || true)
for m in $modelos; do
  if echo "$tem" | grep -q "$m"; then
    echo -e "  ${V}✅${F} $m já baixado"
  else
    echo "Baixando $m (uma vez; alguns minutos)..."
    docker compose exec -T ollama ollama pull "$m"
  fi
done
mkdir -p saida
docker compose exec -T ollama ollama list > saida/modelos.txt 2>/dev/null || true

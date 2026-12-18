#!/usr/bin/env bash
# make diagnostico - junta tudo que o instrutor precisa para te ajudar.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
echo "== docker version =="; docker --version; docker compose version 2>/dev/null
echo; echo "== containers =="; docker compose ps 2>/dev/null
echo; echo "== modelos de IA =="; docker compose exec -T ollama ollama list 2>/dev/null || echo "ollama fora do ar"
echo; echo "== memoria (docker stats) =="; docker stats --no-stream 2>/dev/null | head -6
echo; echo "== status da trilha =="; bash scripts/status.sh 2>/dev/null || true

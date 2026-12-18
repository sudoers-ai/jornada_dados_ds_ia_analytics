#!/usr/bin/env bash
# make conferir e=N - confere UMA etapa da trilha (0 a 6). A logica em liga/trilha.py.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
e="${1:-}"
case "$e" in
  [0-6]) ;;
  *) echo "uso: make conferir e=N   (N de 0 a 6)"
     echo "     Para conferir um chamado: make conferir c=j1"; exit 1 ;;
esac
exigir_no_ar || exit 1
no_jupyter python -m liga.trilha conferir "$e"

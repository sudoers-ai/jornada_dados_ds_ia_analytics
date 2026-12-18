#!/usr/bin/env bash
# make limpar - APAGA os containers e volumes DESTE projeto e so deles.
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; R="\033[91m"; N="\033[1m"; F="\033[0m"
projeto=$(docker compose config 2>/dev/null | sed -n 's/^name: *//p' | head -1)
if [ -z "$projeto" ]; then
  echo -e "  ${R}❌${F} não consegui ler o docker-compose.yml. O Docker está aberto? (make verificar)"; exit 1
fi
echo
echo -e "${N}Vai ser APAGADO (sem volta):${F} os containers e os volumes (o Data Warehouse,"
echo "  o glossário e os modelos de IA baixados) deste repositório."
echo "  O seu resolucao.py e os seus arquivos continuam na pasta."
echo
if [ "${SIM:-}" != "1" ]; then
  read -r -p "  Para confirmar, digite APAGAR: " resposta
  [ "$resposta" != "APAGAR" ] && { echo "  Nada foi apagado."; echo; exit 0; }
fi
if ! docker compose down -v; then
  echo; echo -e "  ${R}❌${F} o Docker não conseguiu apagar tudo: leia a mensagem e rode de novo."; echo; exit 1
fi
echo; echo -e "  ${V}✅${F} ambiente apagado. Para recomeçar: make subir"; echo

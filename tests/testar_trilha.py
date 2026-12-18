# -*- coding: utf-8 -*-
"""
Executa a trilha do jeito que o aluno faria: do zero, aplica o gabarito de cada
etapa e confere que a etapa passa.

Ferramenta de quem MANTEM o repositorio:

    make testar-trilha

Guarda o seu resolucao.py antes e devolve no fim. Falha se a etapa em branco
NAO reprova, ou se a etapa com o gabarito NAO passa. Precisa do ambiente no ar
(a conferencia fala com a IA local e com o banco).
"""
import contextlib
import io
import os
import re
import shutil
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import etapas, gabarito, trilha          # noqa: E402
from liga.banco import R, V, F, C                   # noqa: E402

ANSI = re.compile(r"\x1b\[[0-9;]*m")


def conferir(n):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        cod = trilha.cmd_conferir(n)
    return cod


def main():
    ARQ = trilha.ARQ
    with open(ARQ, encoding="utf-8") as f:
        original = f.read()
    erros = []
    try:
        # vermelho: em branco, cada etapa que conta reprova
        with open(ARQ, "w", encoding="utf-8") as f:
            f.write(original)
        for n in etapas.CONTAM:
            if conferir(n) == 0:
                erros.append("etapa %d passou em BRANCO (deveria reprovar)" % n)
                print("  %s❌ etapa %d passou em branco%s" % (R, n, F))
        # verde: aplica o gabarito de cada etapa e confere
        for n in etapas.CONTAM:
            gabarito.main([str(n)])
        for n in etapas.CONTAM:
            if conferir(n) != 0:
                erros.append("etapa %d nao passou com o gabarito" % n)
                print("  %s❌ etapa %d nao passou com o gabarito%s" % (R, n, F))
            else:
                print("  %s✅%s etapa %d: branco reprova, gabarito passa" % (V, F, n))
    finally:
        with open(ARQ, "w", encoding="utf-8") as f:
            f.write(original)

    print()
    if erros:
        print("%s❌ %d problema(s) na trilha.%s" % (R, len(erros), F))
        return 1
    print("%s✅ trilha: as %d etapas que contam reprovam em branco e passam com o gabarito.%s"
          % (V, len(etapas.CONTAM), F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# -*- coding: utf-8 -*-
"""
Prova publica (roda nos servidores gratuitos do GitHub): confere que, com o
resolucao.py EM BRANCO (como vem no repositorio), todas as etapas que contam
REPROVAM. E a garantia de que o repositorio publico nao traz gabarito vazado.

    make testar-sem-solucao   (etapas reprovam + chamados reprovam + testar-docs)

So LE o resolucao.py do repositorio. Nao imprime nenhum numero nem resposta:
so o nome da etapa e reprovado/ok. As etapas em branco reprovam na checagem de
"funcao ainda nao preenchida", sem chamar a IA.
"""
import contextlib
import io
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import etapas, trilha                     # noqa: E402
from liga.banco import R, V, F                       # noqa: E402


def reprova(n):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        cod = trilha.cmd_conferir(n)
    return cod != 0


def main():
    vazaram = []
    for n in etapas.CONTAM:
        if reprova(n):
            print("  %s✅%s etapa %d reprova em branco" % (V, F, n))
        else:
            vazaram.append(n)
            print("  %s❌%s etapa %d passou EM BRANCO (gabarito vazado?)" % (R, F, n))
    print()
    if vazaram:
        print("%s❌ %d etapa(s) passaram em branco.%s" % (R, len(vazaram), F))
        return 1
    print("%s✅ as %d etapas que contam reprovam em branco.%s" % (V, len(etapas.CONTAM), F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

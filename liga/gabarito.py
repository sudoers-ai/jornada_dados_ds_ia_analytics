# -*- coding: utf-8 -*-
"""
make gabarito e=N  -  escreve a resposta pronta da etapa N em resolucao.py.

Copia a(s) funcao(oes) da etapa (ver liga/etapas.py) de gabarito/resolucao_pronto.py
para resolucao.py, trocando so essas funcoes e deixando as suas outras como estao.
"""
import re
import sys

from liga import etapas
from liga.banco import RAIZ, V, A, R, C, N, F
import os

ALUNO = os.path.join(RAIZ, "resolucao.py")
PRONTO = os.path.join(RAIZ, "gabarito", "resolucao_pronto.py")


def funcoes_de(texto):
    """{nome: bloco} das funcoes de topo (do 'def' ate o proximo 'def' ou o fim)."""
    linhas = texto.splitlines(keepends=True)
    blocos, nome, atual = {}, None, []
    for l in linhas:
        m = re.match(r"^def (\w+)\s*\(", l)
        if m:
            if nome:
                blocos[nome] = "".join(atual)
            nome, atual = m.group(1), [l]
        elif nome:
            atual.append(l)
    if nome:
        blocos[nome] = "".join(atual)
    return blocos


def main(args):
    if len(args) != 1 or not args[0].isdigit() or int(args[0]) not in etapas.ETAPAS:
        print("uso: make gabarito e=N   (N de 1 a %d)" % etapas.ULTIMA)
        return 2
    n = int(args[0])
    funcs = etapas.funcoes(n)
    if not funcs:
        print("  A etapa %d nao tem resposta de codigo (e so o ambiente)." % n)
        return 0
    with open(ALUNO, encoding="utf-8") as f:
        aluno = f.read()
    with open(PRONTO, encoding="utf-8") as f:
        prontos = funcoes_de(f.read())
    blocos_aluno = funcoes_de(aluno)
    for nome in funcs:
        if nome not in prontos or nome not in blocos_aluno:
            print("%s❌ nao achei a funcao %s nos arquivos.%s" % (R, nome, F))
            return 1
        aluno = aluno.replace(blocos_aluno[nome], prontos[nome])
    with open(ALUNO, "w", encoding="utf-8") as f:
        f.write(aluno)
    print("%s✅ gabarito da etapa %d escrito em resolucao.py: %s%s"
          % (V, n, F, ", ".join(funcs)))
    print("   Confira: %smake conferir e=%d%s   (e compare com o que voce tinha)" % (N, n, F))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

# -*- coding: utf-8 -*-
"""
Confere se a documentacao e a estrutura do repositorio dizem a MESMA coisa.
Roda SEM banco e SEM Docker:

    python3 tests/conferir_docs.py

O que e conferido:
  1. todo link relativo e toda imagem citada nos .md existe;
  2. todo `make <alvo>` citado existe no Makefile;
  3. todo `e=<etapa>` citado e uma etapa da trilha (0 a 6);
  4. todo `c=<chamado>` citado e um chamado valido (j1..s3, ou 0);
  5. cada etapa que conta tem o roteiro (trilha/<pasta>/README.md);
  6. cada chamado em cenarios/ tem os 6 arquivos;
  7. resolucao.py e gabarito/resolucao_pronto.py definem as funcoes das etapas.
"""
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
from liga import etapas                             # noqa: E402

V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "node_modules", ".ipynb_checkpoints", "__pycache__", "chamados"}


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


# 1. links e imagens ------------------------------------------------------
n_links = 0
for arq in arquivos(".md"):
    texto = ler(arq)
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2, 3, 4. comandos make, e= e c= -----------------------------------------
_mk = ler("Makefile") + ("\n" + ler("liga.mk") if os.path.exists(os.path.join(RAIZ, "liga.mk")) else "")
alvos_make = set(re.findall(r"^([a-zA-Z0-9_-]+):", _mk, re.M))
ETAPAS = {str(n) for n in etapas.ETAPAS} | {"N"}
CHAMADOS = set(re.findall(r"([jps][1-3])", " ".join(os.listdir(os.path.join(RAIZ, "cenarios"))))) | {"0", "j1"}
n_make = 0
for arq in list(arquivos(".md")) + ["Makefile"]:
    texto = ler(arq)
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "install", "git"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: `make %s` nao existe no Makefile" % (arq, alvo))
        for e in re.findall(r"\be=(\w+)", resto):
            if e not in ETAPAS:
                erros.append("%s: `make %s e=%s`: a trilha vai de 0 a %d" % (arq, alvo, e, etapas.ULTIMA))
        for c in re.findall(r"\bc=([\w]+)", resto):
            if c not in CHAMADOS:
                erros.append("%s: `make %s c=%s`: chamado desconhecido" % (arq, alvo, c))

# 5. roteiros das etapas --------------------------------------------------
for n in etapas.CONTAM:
    if not os.path.exists(os.path.join(RAIZ, etapas.roteiro(n))):
        erros.append("falta o roteiro da etapa %d: %s" % (n, etapas.roteiro(n)))

# 6. arquivos de cada chamado ---------------------------------------------
cen = os.path.join(RAIZ, "cenarios")
for c in sorted(os.listdir(cen)):
    if not re.match(r"^[jps][1-3]$", c):
        continue
    for arq in ("chamado.md", "dica1.md", "dica2.md", "dica3.md", "consulta.sql", "conferir.sql", "desfazer.sql"):
        if not os.path.isfile(os.path.join(cen, c, arq)):
            erros.append("cenarios/%s: falta %s" % (c, arq))

# 7. funcoes de resolucao.py e do gabarito --------------------------------
need = {f for n in etapas.CONTAM for f in etapas.funcoes(n)}
for arq in ("resolucao.py", os.path.join("gabarito", "resolucao_pronto.py")):
    defs = set(re.findall(r"^def (\w+)\s*\(", ler(arq), re.M))
    for f in need - defs:
        erros.append("%s: falta a funcao %s" % (arq, f))

print("links: %d   comandos make: %d" % (n_links, n_make))
if erros:
    for e in erros:
        print("%s❌%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%s✅ Documentação e estrutura consistentes.%s" % (V, F))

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
  7. resolucao.py define as funcoes das etapas.
  8. o gabarito nao volta ao repositorio publico (o alvo de mesmo nome so
     diz onde procurar ajuda);
  9. a etapa 1 nao entrega a resposta;
 10. quem travou e mandado a uma secao de ajuda que existe.
"""
import hashlib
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

# 7. funcoes de resolucao.py ----------------------------------------------
need = {f for n in etapas.CONTAM for f in etapas.funcoes(n)}
defs = set(re.findall(r"^def (\w+)\s*\(", ler("resolucao.py"), re.M))
for f in need - defs:
    erros.append("resolucao.py: falta a funcao %s" % f)

# o gabarito da trilha fica so no repositorio privado de provas -----------
for _raiz, _pastas, _nomes in os.walk(RAIZ):
    _pastas[:] = [p for p in _pastas
                  if p not in {".git", "__pycache__", "saida", "chamados", "node_modules", ".ipynb_checkpoints"}]
    for _n in _nomes:
        _rel = os.path.relpath(os.path.join(_raiz, _n), RAIZ)
        if any(p.startswith("gabarito") for p in _rel.split(os.sep)):
            erros.append("%s: o gabarito fica so no repositorio privado de provas" % _rel)
        elif _rel == "resolucao.py":
            continue   # e o arquivo que o aluno preenche: mudar aqui trava o git pull dele
        elif _n == "Makefile" or _n.endswith((".py", ".sh", ".md", ".txt", ".ipynb", ".yml", ".mk")):
            with open(os.path.join(_raiz, _n), encoding="utf-8", errors="replace") as _fh:
                if re.search(r"make +gabarit[o]", _fh.read()):
                    erros.append("%s: ainda oferece o atalho de gabarito" % _rel)
# o resolucao.py publicado cita o alvo: ele existe, so mostra o aviso e nada mais.
_AVISO = ('gabarito:\n\t@echo "O gabarito não vem com o curso. '
          'Travou? Leia o Travou? do README."')
_regras = re.findall(r"^gabarit[o][\w-]*[ \t]*:.*(?:\n(?:\t.*|#.*|[ \t]*$))*", ler("Makefile"), re.M)
_regras = ["\n".join(l for l in r.split("\n") if l.strip() and not l.startswith("#")) for r in _regras]
if _regras != [_AVISO]:
    erros.append("Makefile: o alvo gabarito tem de existir e so mostrar o aviso de que ele nao vem com o curso")
if "**Travou?**" not in ler("README.md"):
    erros.append("README.md: falta o bloco Travou?, citado pelo aviso do Makefile")

# 9. a etapa 1 nao entrega a resposta -------------------------------------
#    Este arquivo e publico: os trechos vetados ficam como (tamanho, sha256),
#    em minusculas, e ele mesmo passa pela conferencia.
VETADOS = [
    (7, "d4fe6a09dc1546a15d0f08690acb28b9169ab0fd42e6eec9442e94f70954e713"),
    (7, "9da153128fe58eae6ae19353295aced3a014c6ee95143593578727d0b90f45a2"),
    (9, "b478cc8d84620f7c6be6548b82ea7739bc8ef0bff01591b2ab185fbf681f8ad9"),
    (9, "adc45b6da7d3dbe52f641e2989ac7fd752ecff065d99c6d1ea61eb5ddde7c379"),
    (8, "6d5fface46b3ad861efe1e8c5ae7c606032eaa292bb56925add7d45ae818bb4e"),
    (8, "932fcc069a0cf3e59a8eb25e95fb141b9d9bc7c8fc0306810e7d71ef5b2c5d12"),
]
for _arq in list(arquivos(".md")) + [os.path.join("tests", "conferir_docs.py")]:
    for _i, _linha in enumerate(ler(_arq).lower().splitlines(), 1):
        if any(hashlib.sha256(_linha[j:j + n].encode("utf-8")).hexdigest() == resumo
               for n, resumo in VETADOS for j in range(len(_linha) - n + 1)):
            erros.append("%s:%d: entrega a resposta da etapa 1" % (_arq, _i))

# quem travou e mandado a uma secao de ajuda que existe ---------------------
_titulos, _citados = set(), []
for _raiz, _pastas, _nomes in os.walk(RAIZ):
    _pastas[:] = [p for p in _pastas if p not in {".git", "__pycache__", "saida", "node_modules", ".ipynb_checkpoints"}]
    for _n in _nomes:
        if not _n.endswith((".md", ".py", ".sh")) or _n == "conferir_docs.py":
            continue
        with open(os.path.join(_raiz, _n), encoding="utf-8", errors="replace") as _fh:
            _txt = _fh.read()
        if _n.endswith(".md"):
            _titulos.update(re.sub(r"^\W+", "", t).strip() for t in re.findall(r"^#+[ \t]+(.+)$", _txt, re.M))
        for _s in re.findall(r"Leia\s+o\s+«([^»]+)»\s+d[ao]\s+(?:etapa|curso),", _txt):
            _citados.append((os.path.relpath(os.path.join(_raiz, _n), RAIZ), _s))
for _arq, _s in _citados:
    if _s not in _titulos:
        erros.append("%s: manda ler o «%s», e nenhuma secao tem esse titulo" % (_arq, _s))

print("links: %d   comandos make: %d" % (n_links, n_make))
if erros:
    for e in erros:
        print("%s❌%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%s✅ Documentação e estrutura consistentes.%s" % (V, F))

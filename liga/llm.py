# -*- coding: utf-8 -*-
"""
O cliente da IA local (Ollama), com as chamadas FIXAS para a conferencia sair
igual em qualquer maquina.

    from liga.llm import gerar, responder, embutir
    gerar("Escreva apenas um SELECT que conte os pedidos.")   # texto
    embutir(["devolucao", "ticket medio"])                    # vetores de 384

Por que a resposta e (quase) a mesma toda vez:

  * temperatura 0 e semente fixa  -> amostragem gulosa, sem sorteio
  * top_k 1 e top_p 1             -> so o token mais provavel
  * o mesmo modelo e a mesma versao (liga/modelos.py)

Mesmo assim, um modelo pequeno nao e um banco: a conferencia NUNCA compara o
texto palavra por palavra. Ela roda o SQL gerado e confere o NUMERO, ou olha a
FONTE que o RAG recuperou (isso sim e deterministico). Ver docs/avaliacao.md.
"""
import json as _json
import os

import requests

from liga import modelos

URL = os.getenv("OLLAMA_URL", "http://ollama:11434").rstrip("/")
SEMENTE = 0
TEMPO_LIMITE = 120

_OPCOES = {"temperature": 0, "seed": SEMENTE, "top_k": 1, "top_p": 1, "num_ctx": 4096}


class ErroDaIA(Exception):
    """A IA local nao respondeu. A mensagem diz o que conferir."""


def _post(caminho, carga):
    try:
        r = requests.post(URL + caminho, json=carga, timeout=TEMPO_LIMITE)
        r.raise_for_status()
        return r.json()
    except requests.RequestException as e:
        raise ErroDaIA("a IA local (Ollama) nao respondeu em %s: %s. Ela esta no ar? (make status)"
                       % (URL, str(e).splitlines()[0][:150])) from None


def responder(mensagens, formato=None, num_predict=512):
    """Uma conversa (lista de {'role','content'}); devolve o texto da resposta."""
    opcoes = dict(_OPCOES, num_predict=num_predict)
    carga = {"model": modelos.GERACAO, "messages": mensagens, "stream": False, "options": opcoes}
    if formato:
        carga["format"] = formato                   # "json" forca uma saida JSON
    dados = _post("/api/chat", carga)
    return dados.get("message", {}).get("content", "")


def gerar(prompt, system=None, formato=None, num_predict=512):
    """Uma pergunta so; devolve o texto da resposta."""
    mensagens = []
    if system:
        mensagens.append({"role": "system", "content": system})
    mensagens.append({"role": "user", "content": prompt})
    return responder(mensagens, formato=formato, num_predict=num_predict)


def embutir(textos):
    """Devolve a lista de vetores (384 numeros cada) para uma lista de textos."""
    um_so = isinstance(textos, str)
    carga = {"model": modelos.EMBED, "input": [textos] if um_so else list(textos)}
    dados = _post("/api/embed", carga)
    vetores = dados.get("embeddings") or []
    if um_so:
        return vetores[0] if vetores else []
    return vetores


# ------------------------------------------------------------------ ajudas
def so_sql(texto):
    """Tira cercas de markdown e prosa: devolve so o comando SQL."""
    t = texto.strip()
    if "```" in t:
        partes = t.split("```")
        if len(partes) >= 3:
            t = partes[1]
        t = t.split("\n", 1)[-1] if t.lower().startswith("sql") else t
    return t.strip().rstrip(";").strip()


def primeiro_json(texto):
    """Acha o primeiro objeto JSON no texto e o devolve como dict (ou {})."""
    t = texto.strip()
    inicio = t.find("{")
    fim = t.rfind("}")
    if inicio < 0 or fim <= inicio:
        return {}
    try:
        return _json.loads(t[inicio:fim + 1])
    except ValueError:
        return {}


def no_ar():
    """A IA local responde e os dois modelos estao baixados?"""
    try:
        tags = _post("/api/tags", {}) if False else requests.get(URL + "/api/tags", timeout=10).json()
    except Exception:                               # noqa: BLE001
        return False, "a IA local nao respondeu"
    baixados = {m.get("name", "").split(":")[0]: m.get("name") for m in tags.get("models", [])}
    nomes = {m.get("name") for m in tags.get("models", [])}
    faltam = [m for m in modelos.TODOS if m not in nomes and m.split(":")[0] not in baixados]
    if faltam:
        return False, "faltam modelos: %s (rode make subir)" % ", ".join(faltam)
    return True, "ok"

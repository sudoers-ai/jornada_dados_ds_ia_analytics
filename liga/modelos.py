# -*- coding: utf-8 -*-
"""
Os modelos de IA que a disciplina usa, com VERSAO FIXA.

A reproducibilidade da conferencia depende de tres coisas:

  1. a MESMA imagem do Ollama       (docker-compose.yml: ollama/ollama:0.5.4)
  2. os MESMOS modelos               (as tags abaixo)
  3. as MESMAS opcoes de chamada     (temperatura 0 e semente fixa; ver liga/llm.py)

O `make subir` baixa os modelos abaixo e grava o digest de cada um em
`saida/modelos.txt`. O `make verificar-modelos` compara o digest baixado com
o digest esperado (DIGEST), para garantir que e o mesmo peso em toda maquina.
"""

# modelo de geracao de texto (NL-to-SQL, resposta ao usuario, abstencao)
GERACAO = "qwen2.5:1.5b-instruct"

# modelo de embeddings (384 dimensoes): o RAG sobre o glossario de indicadores
EMBED = "all-minilm"
DIM_EMBED = 384

# a lista que o `make subir` baixa
TODOS = [GERACAO, EMBED]

# digest esperado de cada modelo (sha256 do manifesto no registro do Ollama).
# Preenchido a partir de `ollama list --digest` na primeira vez que o
# laboratorio e montado; o `make verificar-modelos` confere. Vazio = so avisa.
# os IDs abaixo foram gravados na montagem do laboratorio (ollama list).
DIGEST = {
    GERACAO: "65ec06548149",
    EMBED: "1b226e2802db",
}

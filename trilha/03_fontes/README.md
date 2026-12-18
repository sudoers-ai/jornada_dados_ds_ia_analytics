# Etapa 3 — As fontes (RAG sobre o glossário)

## A ideia

Quando o glossário cresce, a lista inteira não cabe no prompt. O **RAG** busca só a
definição mais parecida com a pergunta e a traz como fonte. A busca é
**determinística**: o mesmo embedding sempre acha a mesma definição (o modelo de
embeddings tem versão fixa).

## Sua vez

Em `resolucao.py`, preencha `recuperar(pergunta, k=1)`: devolva os `k` indicadores
mais próximos da pergunta. Você já tem a função pronta `buscar_glossario(pergunta, k)`
(ela usa `llm.embutir` e o pgvector).

## Confira

```bash
make conferir e=3
```

# Etapa 1 — Perguntar em português (NL-to-SQL)

## A história

A diretora pergunta em português e o Oráculo (a IA) responde com um número bonito.
E **errado**: para "qual foi o faturamento?" ele somou pedidos cancelados e
devolvidos junto. O algoritmo da IA estava certo; a **consulta** estava errada,
porque ela não usou a definição da métrica.

## O que você vai medir primeiro

Pedir a um modelo pequeno (1,5 B, rodando na sua máquina) para **escrever o SQL do
zero** é instável: ele erra cerca de 1 em cada 3 perguntas e muda a consulta de uma
vez para a outra. A saída confiável é outra: deixar a IA **escolher a métrica certa
do glossário** e rodar a **fórmula de referência** daquela métrica. A IA escolhe; o
número vem do glossário, não do texto da IA.

## Sua vez

No arquivo `resolucao.py`, preencha duas funções:

* `metrica_da_pergunta(pergunta)` — peça à IA, com `llm.gerar(..., formato="json")`,
  para escolher o `id` do indicador do glossário que responde à pergunta (ou `None`).
  Use `dados.indicadores()` para listar os indicadores no prompt.
* `numero(pergunta)` — escolha a métrica e rode a fórmula dela com `rodar_formula(...)`.

## Confira

```bash
make conferir e=1
```

Ele roda a sua `numero()` nas perguntas de referência e confere que o número bate.
Travou? `make gabarito e=1` escreve a resposta pronta em `resolucao.py`.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [IA  Ensinando Máquinas a Compreender Nossas Intenções](https://www.youtube.com/shorts/e98izH1LUXU) — corte rápido
- [Texto para SQL usando Inteligência Artificial (LLM)](https://www.youtube.com/watch?v=fPJu9pHw4P8)
<!-- videos:fim -->

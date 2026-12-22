# Etapa 1 — Perguntar em português (NL-to-SQL)

## A história

A diretora pergunta em português e o Oráculo (a IA) responde com um número bonito.
E **errado**: para "qual foi o faturamento?" ele somou pedidos cancelados e
devolvidos junto. O algoritmo da IA estava certo; a **consulta** estava errada,
porque ela não usou a definição da métrica.

## O que você vai medir primeiro

Pedir a um modelo pequeno (1,5 B, rodando na sua máquina) para **escrever o SQL do
zero** não dá certo: no que foi medido, ele acertou no máximo 2 de 6 perguntas, e
muitas consultas nem rodam (citam tabela que não existe). A saída confiável é outra:
deixar a IA **escolher a métrica certa do glossário** e rodar a **fórmula de
referência** daquela métrica. A IA escolhe; o número vem do glossário, não do texto
da IA.

## Sua vez

No arquivo `resolucao.py`, preencha duas funções:

* `metrica_da_pergunta(pergunta)` — peça à IA, com `llm.gerar(..., formato="json")`,
  para escolher o `id` do indicador do glossário que responde à pergunta (ou `None`).
  Use `dados.indicadores()` para listar os indicadores no prompt.
* `numero(pergunta)` — escolha a métrica e rode a fórmula dela com `rodar_formula(...)`.

> **Dica: a pergunta sobre o futuro é a que mais engana.** Um modelo pequeno tende a
> empurrá-la para o indicador mais parecido (a previsão de vendas vira "faturamento"),
> e só escrever "se nenhum responder, use nenhum" costuma não bastar. O que funcionou
> melhor no que foi medido foi um truque: peça no mesmo JSON uma segunda chave, que
> classifica o pedido, e deixe a decisão com o seu código.
>
> Um exemplo de outro problema, só para mostrar o formato: num programa que encaminha
> os e-mails de uma loja, peça `{"setor": ..., "tipo": ...}`, em que `tipo` é `"duvida"`
> ou `"reclamacao"`. No código, toda reclamação vai para uma pessoa, seja qual for o
> setor que o modelo escolheu. Descubra que classificação serve para a sua pergunta.
>
> Ponha as instruções e a lista de indicadores no `system=`; no `prompt` vai só a
> pergunta. Se ainda errar, mude o texto do pedido e confira de novo.

## Confira

```bash
make conferir e=1
```

Ele roda a sua `numero()` nas perguntas de referência e confere que o número bate.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Perguntas frequentes» do curso, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [IA  Ensinando Máquinas a Compreender Nossas Intenções](https://www.youtube.com/shorts/e98izH1LUXU) — corte rápido
- [Texto para SQL usando Inteligência Artificial (LLM)](https://www.youtube.com/watch?v=fPJu9pHw4P8)
<!-- videos:fim -->

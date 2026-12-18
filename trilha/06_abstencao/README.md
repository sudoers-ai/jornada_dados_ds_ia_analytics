# Etapa 6 — Quando não responder (abstenção)

## A ideia

O pior de uma IA de analytics não é errar: é **inventar com confiança**. Se o
glossário não tem a métrica que a pergunta pede ("qual a previsão de vendas?"), a
resposta certa é **"não sei"**.

## Sua vez

Em `resolucao.py`, preencha `responder_ou_abster(pergunta, perfil="analista")`:

```python
{"abstem": bool, "recusado": bool, "indicador": <id|None>,
 "numero": <valor|None>, "resposta": <texto>}
```

* sem métrica no glossário → `abstem=True` ("não sei");
* indicador restrito e perfil sem acesso → `recusado=True`;
* caso contrário → o número com a definição.

## Confira

```bash
make conferir e=6
```

Fez as seis? Siga para os chamados do dia a dia: `make cenarios`.

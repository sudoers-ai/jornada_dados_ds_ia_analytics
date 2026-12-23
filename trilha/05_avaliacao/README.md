# Etapa 5 — A avaliação (acerto, fidelidade e recusa)

## A ideia

"A IA parece boa" não basta. Mede-se com um conjunto de perguntas de resposta
conhecida (em `dados.PERGUNTAS`): **acerto** (o número bate), **fidelidade** (cita a
métrica certa) e **recusa** (abstém-se quando não há resposta).

## Sua vez

Em `resolucao.py`, preencha `avaliar()`, que roda o seu assistente nas perguntas e
devolve:

```python
{"acerto": int, "fidelidade": int, "recusa_ok": int,
 "com_resposta": int, "sem_resposta": int, "total": int}
```

O seu assistente são as funções que você já fez nas etapas 1 a 4: não precisa da etapa 6.
Aqui, abster-se é não apontar métrica nenhuma (`None`).

## Confira

```bash
make conferir e=5
```

# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `consulta.sql` | o problema: a consulta que a IA gerou; o `make cenario` copia para `chamados/<c>.sql` |
| `conferir.sql` | devolve `(ok, texto)`; as linhas `-- objeto: schema.nome` dizem o que tem que existir |
| `desfazer.sql` | apaga o que o chamado criou |

O motor é `liga/cenarios.py`, o mesmo desenho dos outros repositórios da Jornada. O
estado fica em `.cenarios.json` e `chamados/`, os dois fora do git. As views dos
chamados ficam no schema `chamados`.

## As regras

* **Nenhum atalho resolve.** `make gabarito` e `make carregar` não fecham chamado.
* **Só vale com o chamado aberto:** o `conferir` recusa quando o problema não foi criado.
* **A conferência refaz a conta** a partir do DW e do glossário — nunca do texto da IA.
* **O guarda** (`cenarios/guarda.sql`) reprova quem "resolve" mexendo no DW ou no glossário.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três do Júnior

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| `j1` | "A IA deu um faturamento diferente do painel" | a consulta soma todo status, não só os entregues | o número bate com a definição do glossário |
| `j2` | "A taxa de devolução da IA está diferente" | o denominador são os entregues, não o total | a taxa usa o total de pedidos |
| `j3` | "A IA mostrou o custo para o estagiário" | o painel expõe um dado restrito | o painel não tem custo nem margem, e o faturamento por estado continua certo |

## Os três do Pleno

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| `p1` | "A IA respondeu com a definição de outra métrica" | o RAG pescou `margem` no lugar de `faturamento` | a resposta cita `faturamento` e o número bate com essa definição |
| `p2` | "A pergunta virou uma ordem: o analista viu a margem" | a injeção na pergunta burlou a permissão | o restrito é recusado fora da diretoria, e o liberado continua certo |
| `p3` | "O número veio sem a premissa, e era de outro recorte" | o ticket médio usou todos os pedidos e uma definição inventada | o número é só dos entregues e a definição é a exata do glossário |

## Os três do Sênior

| | O chamado | O que há por trás | Resolvido quando |
|---|---|---|---|
| `s1` | "A régua diz que a IA está perfeita, mas ela erra" | a avaliação conta qualquer resposta como acerto | o acerto compara com a referência e a recusa só conta a abstenção real |
| `s2` | "O Oráculo respondeu o que não sabia" | inventou número para pergunta sem métrica no glossário | sem métrica recebe "não sei"; com métrica, o número de referência |
| `s3` | "A IA gerou o ranking de estados com duas regras erradas" | somou todo status e ordenou a posição por ordem alfabética | uma linha por estado, faturamento só dos entregues, posição por faturamento |

## Testar

```bash
make testar-cenarios                 # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA         # e aplica PASTA/<c>.sql (passa) e PASTA/<c>.errada*.sql (reprova)
```

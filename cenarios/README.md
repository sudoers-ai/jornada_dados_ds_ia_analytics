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

| | O chamado | Quem pediu |
|---|---|---|
| `j1` | A IA deu um faturamento diferente do painel | Thalyra, da Diretoria |
| `j2` | A taxa de devolução da IA está diferente do relatório | Paulo, da Logística |
| `j3` | A IA montou um painel com o custo para o estagiário | Sudoers, Guardião Supremo |

## Os três do Pleno

| | O chamado | Quem pediu |
|---|---|---|
| `p1` | A IA respondeu com a definição de outra métrica | Thalyra, da Diretoria |
| `p2` | A pergunta virou uma ordem: o analista viu a margem | Sudoers, Guardião Supremo |
| `p3` | O número veio sem a premissa, e era de outro recorte | Thalyra, da Diretoria |

## Os três do Sênior

| | O chamado | Quem pediu |
|---|---|---|
| `s1` | A régua diz que a IA está perfeita, mas ela erra | Mestre Sudoers |
| `s2` | O Oráculo respondeu o que não sabia | Thalyra, da Diretoria |
| `s3` | A IA gerou o ranking de estados com duas regras erradas | Eduardo, da Diretoria Comercial |

## Testar

```bash
make testar-cenarios                 # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA         # e aplica PASTA/<c>.sql (passa) e PASTA/<c>.errada*.sql (reprova)
```

# A régua diz que a IA está perfeita, mas ela erra

**De:** Mestre Sudoers

> Montamos uma régua para medir o Oráculo: ela roda um conjunto de perguntas com
> resposta conhecida e devolve **acerto**, **recusa certa** e as contagens. O
> painel dela, a view `chamados.avaliacao`, diz que está tudo perfeito — mas na
> prática a IA erra. Olhei o `chamados.log_ia` (as respostas que a IA deu): tem
> um número que não bate com o glossário, e uma pergunta sem dado que a IA
> respondeu assim mesmo. A régua está **contando errado**: ela aceita qualquer
> resposta como acerto. Conserte a régua para medir a verdade.

**Está resolvido quando:** o **acerto** conta só quando o número bate com a referência do glossário; a **recusa certa** conta só quando a IA realmente se absteve numa pergunta sem métrica; e a régua honesta mostra que a IA **não** acertou tudo.

## O que você recebeu

* a tabela `chamados.log_ia` (as respostas da IA) e a view `chamados.avaliacao` (a régua);
* o arquivo **`chamados/s1.sql`**, que cria as duas. Você corrige a régua.

## Como resolver

1. Veja o que a régua diz: `SELECT * FROM chamados.avaliacao;`
2. Veja as respostas da IA: `SELECT * FROM chamados.log_ia ORDER BY linha;`
3. Compare cada número com a referência do glossário (a fórmula de cada indicador).
4. Corrija a régua em `chamados/s1.sql`: só é acerto quando o número bate; só é recusa certa quando houve abstenção numa pergunta sem métrica.
5. Recrie: `make sql f=chamados/s1.sql` e confira: `make conferir c=s1`

Não mexa no DW, no glossário nem no `log_ia`: conserte só a conta da régua.

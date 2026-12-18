# 🛠️ Os comandos (o que cada `make` faz)

| Comando | O que faz |
|---|---|
| `make verificar` | confere Docker, portas e memória antes de subir |
| `make subir` | sobe o banco, a IA local e o JupyterLab, baixa os modelos e carrega os dados |
| `make status` | os serviços e o avanço de cada etapa |
| `make conferir e=N` | confere a etapa N da trilha (0 a 6) |
| `make gabarito e=N` | escreve a resposta pronta da etapa N em `resolucao.py` |
| `make carregar` | recarrega o DW e o glossário (`args=--limpar` refaz) |
| `make verificar-modelos` | mostra os modelos de IA e as versões |
| `make psql` | abre o psql no Data Warehouse |
| `make sql f=...` | roda um arquivo `.sql` no DW |
| `make cenario c=j1` | abre um chamado do dia a dia (`c=0` desfaz) |
| `make dica c=j1` | a próxima dica de um chamado |
| `make conferir c=j1` | confere um chamado |
| `make cenarios` | lista os chamados |
| `make derruba` | para os containers (mantém os dados) |
| `make limpar` | apaga o banco e os modelos (o seu `resolucao.py` fica) |
| `make diagnostico` | junta tudo para o instrutor te ajudar |

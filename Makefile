# ==========================================================================
# Liga Sudoers - IA Generativa para Analytics e Decisao - atalhos
#
#   make ajuda      lista tudo
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (os servicos e cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter

export UID := $(shell id -u)
export GID := $(shell id -g)

# (o aviso do gabarito nao escreve em arquivo nenhum, nem cria o .env)
ifneq ($(MAKECMDGOALS),gabarito)
$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
endif
-include .env
export PORTA_POSTGRES PORTA_JUPYTER PORTA_OLLAMA

# --- familia de imagens e momento dos dados (peca comum: NAO editar liga.mk) ---
# Esta disciplina carrega um Data Warehouse PROPRIO (recorte didatico) em carga/;
# o momento abaixo marca o capitulo da Liga, nao vem da imagem liga-dados. O
# marcador do momento fica em dw.momento, gravado por carga/carregar.sh.
LIGA_SERVICO_BANCO := postgres
LIGA_VOLUME_BANCO  := pgdata
LIGA_DB_NAME       := liga_sudoers_dw
LIGA_CMD_MOMENTO    = $(DC) exec -T postgres psql -tAqX -U sudoers -d liga_sudoers_dw -c "SELECT momento FROM dw.momento LIMIT 1"
include liga.mk

.PHONY: ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter psql sql conferir testar-trilha verificar-modelos \
        cenario dica cenarios testar-cenarios testar-docs testar-sem-solucao testar-com-solucao gabarito

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - IA Generativa para Analytics e Decisao"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 0 ambiente, 1 NL-to-SQL, 2 a conversa,"
	@echo "  3 as fontes (RAG), 4 permissoes e injecao, 5 a avaliacao, 6 abstencao"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso ## sobe o banco, a IA local e o JupyterLab e carrega os dados
	$(DC) up -d
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@bash scripts/puxar_modelos.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$(or $(PORTA_JUPYTER),9661)"
	@echo "  Primeira vez? Continue em trilha/01_perguntar/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

carregar:    ## carrega o DW e indexa o glossario (args=--limpar apaga e refaz)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh $(args)

verificar-modelos: ## confere a versao/digest dos modelos de IA baixados
	@$(DC) exec -T ollama ollama list
	@echo "  (os modelos e as versoes esperadas estao em liga/modelos.py)"

status:      ## onde eu parei? os servicos e o que ja foi feito em cada etapa
	@bash scripts/status.sh

derruba:     ## para os containers (MANTEM os dados, os modelos e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA o banco e os modelos (o seu resolucao.py fica)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=ollama)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
jupyter:     ## mostra o endereco do JupyterLab
	@echo "  http://localhost:$(or $(PORTA_JUPYTER),9661)"

psql:        ## abre o psql no Data Warehouse (saia com \q)
	@docker exec -it ds_ia_analytics_postgres psql -v ON_ERROR_STOP=1 -U sudoers -d liga_sudoers_dw

sql:         ## roda um arquivo .sql no DW (make sql f=chamados/j1.sql)
	@test -n "$(f)" || (echo "uso: make sql f=caminho/do/arquivo.sql" && exit 1)
	@$(NO_JUPYTER) psql -v ON_ERROR_STOP=1 -U sudoers -d liga_sudoers_dw -h postgres -f $(f)

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=3) ou um chamado (c=j1)
	@if [ -n "$(e)" ]; then \
	   bash scripts/conferir.sh "$(e)"; \
	 elif [ -n "$(c)" ]; then \
	   bash scripts/cenario.sh conferir "$(c)"; \
	 else \
	   echo "uso: make conferir e=N  (etapa 0 a 6)  ou  make conferir c=j1  (um chamado)"; \
	 fi

# o resolucao.py cita este alvo; sem "##" para nao aparecer no make ajuda
gabarito:
	@echo "O gabarito não vem com o curso. Travou? Leia o Travou? do README."

# ---------------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

testar-trilha: ## (manutencao) em branco reprova, com a trilha privada passa (SOLUCOES=<pasta>)
	@test -n "$(SOLUCOES)" || { echo "uso: make testar-trilha SOLUCOES=<pasta>"; exit 1; }
	@bash scripts/esperar.sh
	@bash scripts/trilha_privada.sh "$(SOLUCOES)" $(NO_JUPYTER) python tests/testar_trilha.py $(args)

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

testar-docs: ## (manutencao) confere links, comandos e a familia de imagens
	@$(NO_JUPYTER) python tests/conferir_docs.py
	@python3 checar_familia.py .
	@python3 tests/test_travou_antes.py
	@python3 tests/test_arquivos_do_aluno.py
	@python3 tests/test_aviso_gabarito.py
	@$(MAKE) --no-print-directory conferir-videos

testar-sem-solucao: subir ## (prova publica) etapas e chamados reprovam sem solucao + docs
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_sem_solucao.py
	@$(MAKE) --no-print-directory testar-cenarios
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova privada) aplica SOLUCOES=<pasta>: trilha, solucoes aprovam, erradas reprovam
	@test -n "$(SOLUCOES)" || { echo "uso: make testar-com-solucao SOLUCOES=<pasta>"; exit 1; }
	@test -d "$(SOLUCOES)" || { echo "  A pasta das solucoes nao existe: $(SOLUCOES)"; exit 1; }
	@$(MAKE) --no-print-directory testar-trilha
	@$(MAKE) --no-print-directory testar-cenarios s=$(SOLUCOES)
	@$(MAKE) --no-print-directory testar-docs

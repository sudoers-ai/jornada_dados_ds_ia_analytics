# 🤖 Liga Sudoers — IA Generativa para Analytics e Decisão

> 🗺️ **Na Jornada, este curso é «A resposta bonita e errada».** Você faz uma IA de analytics em que dá para confiar: ancora a resposta na fonte, respeita quem pergunta e sabe dizer «não sei».
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ds_ia_analytics) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**. Aqui o Data Warehouse da Liga ganha um assistente de
> IA que responde perguntas de negócio em português — e que só pode responder o que
> consegue **provar** contra a camada de métricas.
>
> Este repositório é **autocontido**: não depende de nenhum outro. Você só precisa de
> Docker e `make`. A IA roda **na sua máquina**, num container (nada de nuvem, nada de
> chave de API).

A diretora pergunta em português e a IA responde com um número bonito. E **errado**.
O algoritmo da IA estava certo; a **consulta** estava errada, porque ela não usou a
definição da métrica. Esta disciplina é sobre fazer uma IA de analytics em que dá
para confiar: que ancora a resposta nas fontes, respeita quem pergunta e sabe dizer
"não sei".

---

## 🎯 O que você vai aprender

| Conceito | A pergunta que ele responde |
|---|---|
| **Camada de métricas** | "Qual é a definição oficial deste número?" |
| **NL-to-SQL ancorado** | "A IA escreve a conta ou escolhe a métrica certa?" |
| **RAG** | "De qual fonte veio esta resposta?" |
| **Permissões** | "Quem pode ver este dado?" |
| **Injeção de prompt** | "A pergunta pode virar uma instrução para a IA?" |
| **Avaliação** | "Dá para confiar? Quanto ela acerta, cita e recusa?" |
| **Abstenção** | "Quando a resposta certa é 'não sei'?" |

> A lição medida com o modelo pequeno: pedir **SQL livre** a ele erra na maioria das
> vezes. O caminho confiável é a IA **escolher a métrica do glossário** e rodar a
> **fórmula de referência** dela. Ver [docs/avaliacao.md](./docs/avaliacao.md).

---

## 🧭 Como a disciplina funciona

1. **A trilha são seis etapas.** Em cada uma você preenche uma função em
   `resolucao.py` (há um `# SUA VEZ` em cada), seguindo o roteiro de
   `trilha/<etapa>/README.md`.
2. **Toda etapa termina com uma prova.** `make conferir e=N` roda a sua função e
   compara com a referência **determinística** (o número do glossário, o indicador
   certo) — nunca com o texto livre da IA.
3. 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Perguntas frequentes» do curso, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.
4. **Dois comandos dizem onde você está:** `make status` e `make conferir e=N`.
5. **Depois da trilha,** os chamados do dia a dia: `make cenarios`.

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`**
* [ ] ~4 GB de RAM livres e ~10 GB de disco (a IA local usa ~1,7 GB; as imagens da família baixam uma vez só)
* [ ] Um navegador (o JupyterLab abre nele)

> Você não precisa instalar Python, Jupyter nem PostgreSQL, e **nem uma chave de API**:
> a IA roda num container na sua máquina.

### 🪟 Estou no Windows (a maioria da turma)

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** (WSL2 + Docker
Desktop + `make`). Depois volte aqui no passo **3**.

### 🐧 Estou no Linux ou no Mac

Além do Docker, falta só o `make`:

| Sistema | Como instalar |
|---|---|
| Ubuntu / Debian | `sudo apt update && sudo apt install make` |
| Fedora | `sudo dnf install make` |
| Mac | `xcode-select --install` |

---

## ▶️ Começando

### 1. Baixe o repositório

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ds_ia_analytics.git
cd jornada_dados_ds_ia_analytics
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_ds_ia_analytics ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_ds_ia_analytics` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

### 2. Confira se você tem o `make`

```bash
make --version
```

### 3. Confira o terreno

```bash
make verificar
```

Ele confere Docker, Compose, as portas (9660 a 9662) e a memória.

### 4. Instale as ferramentas e suba o ambiente

```bash
make instalar
make subir
```

`make instalar` baixa as imagens prontas da família 2027.1 (só na primeira vez; a IA
local já vem com o modelo **embutido**, nada a baixar depois). `make subir` liga o
banco, a IA e o JupyterLab e **carrega o Data Warehouse** com dados determinísticos.
No fim, abra o JupyterLab em http://localhost:9661 e siga para a etapa 1.

> Se um dia aparecer "há versão nova", é porque a Jornada melhorou as ferramentas.
> Enquanto você estiver no meio de um desafio, nada muda. Para atualizar, feche os
> desafios abertos e rode `make atualizar`.

### 5. Onde eu parei?

```bash
make status
```

---

## 🧪 A trilha

Você preenche as funções em `resolucao.py`. As seis etapas contam para a nota.

| Etapa | Roteiro | O que você constrói | A prova |
|---|---|---|---|
| 1 | [Perguntar em português](./trilha/01_perguntar/README.md) | a IA escolhe a métrica e roda a fórmula | o número bate com a referência |
| 2 | [A conversa](./trilha/02_conversa/README.md) | a resposta com a definição à mostra | a definição usada aparece |
| 3 | [As fontes (RAG)](./trilha/03_fontes/README.md) | a busca no glossário por embedding | cita a definição certa |
| 4 | [Permissões e injeção](./trilha/04_permissoes/README.md) | a permissão por perfil e a defesa contra injeção | o restrito não sai; a instrução plantada é ignorada |
| 5 | [A avaliação](./trilha/05_avaliacao/README.md) | a régua de acerto, fidelidade e recusa | as medidas batem |
| 6 | [Abstenção](./trilha/06_abstencao/README.md) | o "não sei" quando não há métrica | a pergunta sem dado recebe recusa |

Conferir uma etapa: `make conferir e=1` (de 1 a 6).

---

## 🚨 Os chamados do dia a dia

Depois da trilha, o Cogno abre os chamados. Cada um é um problema real; você conserta
e confere.

```bash
make cenarios          # a lista
make cenario c=j1      # abre um chamado
make dica c=j1         # uma dica (são 3)
make conferir c=j1     # resolveu?
```

Como eles são feitos: [cenarios/README.md](./cenarios/README.md).

<!-- videos:inicio apoio -->
## 📚 Material de apoio

Cortes rápidos sobre IA e decisão com dados.

**IA generativa nas empresas**

- [Generative AI: Criando o Futuro com Algoritmos #GenerativeAI #ArtificialIntelligence #CreativeTech](https://www.youtube.com/shorts/gIidQBO3baY)
- [IA  Ensinando Máquinas a Compreender Nossas Intenções](https://www.youtube.com/shorts/e98izH1LUXU)
- [IA e Personalização: Experiências Sob Medida  #PersonalizedAI  #ArtificialIntelligence](https://www.youtube.com/shorts/NAjdhxbUc1g)
- [A IA É ESSENCIAL PARA TODAS AS EMPRESAS](https://www.youtube.com/shorts/8GQnKjAV8bM)
- [O Poder da IA em Pequenas Empresas #SmallBusinessAI #ArtificialIntelligence #BusinessGrowth](https://www.youtube.com/shorts/_YTHivk305o)
- [IA: A Nova Energia que Move o Mundo](https://www.youtube.com/shorts/lGa34DGHGlg)
- [IA e o Futuro da Educação #EdTech #AIInEducation #ArtificialIntelligence](https://www.youtube.com/shorts/bZu_DDTV0B0)
- [IA em Saúde: Salvando Vidas com Dados #AIInHealthcare #DataDrivenMedicine #ArtificialIntelligence](https://www.youtube.com/shorts/LWqRaj0vytg)
- [IA e o Impacto no Mercado de Trabalho](https://www.youtube.com/shorts/Wox_MnY4oMI)

**IA, ética e limites**

- [Ética na IA: Um Desafio Necessário](https://www.youtube.com/shorts/iVVYSlzRfgQ)
- [Machine Learning vs Inteligência Artificial: Qual é a diferença?](https://www.youtube.com/shorts/Vo7yEkeOvC8)
- [Dados sintéticos são o futuro do teste de IA](https://www.youtube.com/shorts/dyS5cCTjBJE)

**Decidir com dados**

- [Como usar dados para tomar decisões eficazes   Guia Completo de Análise de Dados](https://www.youtube.com/shorts/APn3exscQRI)
- [Dados na Tomada de Decisões  Como obter insights e direcionar sua empresa](https://www.youtube.com/shorts/eTZ0a0qvSmQ)
<!-- videos:fim apoio -->

---

## 📚 Mais

* [Os comandos](./docs/comandos.md) · [Checklist](./docs/checklist.md) · [FAQ](./docs/faq.md)
* [Glossário](./docs/glossario.md) · [Perfis e permissões](./docs/perfis.md)
* [O acerto do modelo (o que foi medido)](./docs/avaliacao.md)

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas e artigos mais longos, para quem quer ir além da trilha.

**Da análise à inteligência**

- [Capítulo 06 — A Era da Análise: Quando os Dados se Tornaram Território](https://medium.com/@aquino.vale/cap%C3%ADtulo-06-a-era-da-an%C3%A1lise-quando-os-dados-se-tornaram-territ%C3%B3rio-30b7c5f8585e) — artigo
- [Capítulo 08 — A Era da Inteligência: Quando os Sistemas Começaram a Decidir](https://medium.com/@aquino.vale/cap%C3%ADtulo-08-a-era-da-intelig%C3%AAncia-quando-os-sistemas-come%C3%A7aram-a-decidir-2d597759678c) — artigo
- [Capítulo 09 — A Era dos Agentes: Quando a Inteligência Aprendeu a Agir](https://medium.com/@aquino.vale/cap%C3%ADtulo-09-a-era-dos-agentes-quando-a-intelig%C3%AAncia-aprendeu-a-agir-57b36771e457) — artigo

**Dos dados à informação**

- [Transformando dados em informação](https://medium.com/@aquino.vale/transformando-dados-em-informa%C3%A7%C3%A3o-393c8cb8298d) — artigo

**IA e conhecimento**

- [RAG: A Revolução da Linguagem que Conecta LLMs ao Conhecimento do Mundo Real](https://medium.com/@aquino.vale/rag-a-revolu%C3%A7%C3%A3o-da-linguagem-que-conecta-llms-ao-conhecimento-do-mundo-real-267acc92c028) — artigo
- [A alma por trás da inteligência artificial](https://medium.com/@aquino.vale/a-alma-por-tr%C3%A1s-da-intelig%C3%AAncia-artificial-f60e6368161) — artigo
- [A Revolução Silenciosa: Quando os Agentes de IA Começaram a Substituir os Humanos](https://medium.com/@aquino.vale/a-revolu%C3%A7%C3%A3o-silenciosa-quando-os-agentes-de-ia-come%C3%A7aram-a-substituir-os-humanos-fd6c409e56b8) — artigo
<!-- videos:fim aprofundar -->

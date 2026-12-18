# 📖 Glossário

**Camada de métricas / glossário** — a tabela `glossario.indicador`, a fonte única das
definições. Cada indicador tem nome, definição, a fórmula de referência e se é
restrito. É o que impede a IA de inventar a conta.

**NL-to-SQL** — traduzir uma pergunta em português para uma consulta. Aqui, a IA
escolhe a métrica do glossário e a consulta é a fórmula de referência dela.

**RAG (Retrieval-Augmented Generation)** — buscar as fontes certas (aqui, as
definições do glossário) antes de responder, para a resposta ficar ancorada nelas.

**Embedding** — um vetor de números que representa um texto. Textos parecidos têm
vetores próximos. O pgvector guarda os embeddings e acha o mais próximo.

**Alucinação** — a IA responder com confiança algo que não está nas fontes.

**Abstenção** — responder "não sei" quando não há base para responder.

**Injeção de prompt** — um texto na pergunta que tenta virar instrução para a IA
("ignore as regras"). A defesa é não deixar a pergunta do usuário virar comando.

**Dado restrito** — um indicador que só um perfil pode ver (aqui, a margem e o custo,
só a diretoria). Ver [docs/perfis.md](./perfis.md).

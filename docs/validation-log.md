# Registro Acumulativo de Validação

## Objetivo e escopo

Este registro consolida verificações realizadas durante o desenvolvimento do projeto, para que a etapa final de preparação para o Git não precise repetir todas as checagens.

Escopo: estrutura e estado do repositório, documentação, skills, estado Git e auditorias documentais. Este registro não substitui testes funcionais: uma verificação só deve ser marcada como Concluída quando houver procedimento executado e evidência disponível.

As evidências devem ser duráveis e sanitizadas. Não devem conter tokens, senhas, chaves de API ou dados pessoais. Quando a evidência existir apenas na sessão ou em cache fora do repositório, isso deve ser declarado na entrada.

## Legenda dos status

- Concluída: procedimento executado, resultado obtido e evidência disponível (saída de comando, hash, link ou arquivo). Se a evidência não estiver versionada no repositório, isso deve ser indicado.
- Parcial: parte do escopo foi verificada; o que não foi verificado deve estar explícito.
- Pendente: depende de decisão, autorização ou etapa futura; indicar o próximo passo.
- Não realizada: a verificação não foi executada; indicar o motivo ou a limitação.

## Regras de registro e anti-repetição

1. Uma entrada por verificação. Não agrupar itens incompatíveis em uma única linha.
2. O registro é append-only: não apagar entradas. Correções entram como nova entrada ou como campo "corrigido por".
3. Antes de repetir uma verificação, procurar o ID ou o item no registro. Se houver Concluída com evidência, registrar apenas a referência. Se houver Parcial, executar apenas a lacuna.
4. "Concluída" sem evidência é proibida; usar Parcial ou Não realizada.
5. Distinguir claramente disponibilidade, carregamento prévio e seleção automática de skill. Uma consulta explícita não prova seleção automática.
6. Registrar data em ISO 8601, quando conhecida, e os comandos/versões utilizados.
7. Não registrar segredos, tokens ou credenciais. Redigir valores sensíveis.
8. No preparo final do Git, revisar este log, o `git status --short`, o `git diff --check` e o `git diff --stat` antes de qualquer commit.

## Histórico inicial

### V-001 — Estado Git e estrutura

- Status: Concluída.
- Data: não registrada na sessão.
- Verificação/item: estado atual do Git e estrutura do projeto.
- Arquivos envolvidos: repositório inteiro; `.gitignore`, `AGENTS.md`, `README.md`, `agent/persona.md`, `docs/glossary.md`, `docs/youcom-mcp.md`, `skills/README.md`; `.hermes/`, `agent/knowledge/vulnerability-fundamentals.md` e `skills/vulnerability-analysis/`.
- Procedimento executado: `git status --short`, `git diff --stat`, `git diff --check`, `git ls-files`, `git ls-files --others`, listagem de arquivos e busca por registros de validação/teste/evidência.
- Resultado: 7 arquivos modificados e 3 caminhos não rastreados. Os 7 modificados foram `.gitignore`, `AGENTS.md`, `README.md`, `agent/persona.md`, `docs/glossary.md`, `docs/youcom-mcp.md` e `skills/README.md`. Os 3 não rastreados foram `.hermes/`, `agent/knowledge/vulnerability-fundamentals.md` e `skills/vulnerability-analysis/`. `git diff --check` retornou exit 0, com avisos de LF/CRLF em arquivos com modificações anteriores. Não foram encontrados arquivos de teste, CI ou registros de validação.
- Evidência e localização: saídas da sessão anterior, não persistidas no repositório. Este arquivo, após criado, passa a ser um arquivo não rastreado e entra na decisão de versionamento.
- Pendência/próximo passo: decisão de versionamento dos caminhos não rastreados, inclusive este registro.

### V-002 — Skill vulnerability-analysis

- Status: Concluída.
- Data: não registrada na sessão.
- Verificação/item: identidade e disponibilidade da skill `vulnerability-analysis`.
- Arquivos envolvidos: `skills/vulnerability-analysis/SKILL.md` e `.hermes/skills/vulnerability-analysis/SKILL.md`.
- Procedimento executado: comparação de MD5 das duas cópias; consulta explícita ao catálogo de skills; consulta explícita a `skill_view`.
- Resultado: as duas cópias têm MD5 idêntico `10908a97982239827f0c6f89296c59f4`. A skill está disponível conforme a consulta explícita `skill_view`; uma consulta posterior indicou conteúdo inalterado desde carga anterior. A disponibilidade e o carregamento prévio não equivalem a seleção automática.
- Evidência e localização: saídas da sessão anterior, não persistidas no repositório. O README registra a afirmação de carregamento verificado, sem hash, data ou saída bruta.
- Pendência/próximo passo: registrar hash e status de disponibilidade neste log; decisão de versionamento dos dois arquivos.

### V-003 — Coerência documental

- Status: Parcial.
- Data: não registrada na sessão.
- Verificação/item: coerência e referências de `docs/glossary.md`, `skills/README.md`, `README.md` e `docs/youcom-mcp.md`.
- Arquivos envolvidos: `docs/glossary.md`, `skills/README.md`, `README.md` e `docs/youcom-mcp.md`.
- Procedimento executado: leitura dos arquivos, correções pontuais e buscas por referências antigas. Foram verificadas referências ao README, nomes de seções, endpoint do You.com, ferramentas do perfil gratuito, parâmetros host-only e o exemplo do Claude Code.
- Resultado: as correções aplicadas estão nos arquivos. A checagem foi estática, por leitura e busca; não houveram ferramenta automatizada de links nem teste de uso integrado. Portanto, a coerência textual foi parcialmente validada.
- Evidência e localização: diffs e leituras da sessão, não persistidos no repositório.
- Pendência/próximo passo: checagem final de links/referências, idealmente automatizada ou por checklist; se desejado, teste de integração do MCP do You.com.

## Pendências conhecidas

- Decidir o versionamento dos caminhos não rastreados: `.hermes/`, `agent/knowledge/vulnerability-fundamentals.md`, `skills/vulnerability-analysis/` e este `docs/validation-log.md`.
- Executar o teste ponta a ponta do agente com a skill, em ambiente autorizado; não executado.
- Executar testes de laboratório, se desejado, com escopo e autorização explícitos; não executados.
- Decidir sobre as outras seis skills: migrar para `.hermes/skills/` ou manter como documentação em `skills/`.
- Ampliar a base de conhecimento, hoje restrita a `agent/knowledge/vulnerability-fundamentals.md`.
- Concluir a checagem final de referências cruzadas e links.
- Decidir se `docs/glossary.md` e `docs/youcom-mcp.md` também devem ser citados no `AGENTS.md`, além do README.
- Decidir se as análises de CVE devem ser persistidas no repositório, com fontes, data e divergências registradas.
- Se o uso do You.com for relevante, testar a conexão MCP e a chamada de `you-search`; caso contrário, registrar como não testado.
- Avaliar automação de CI para links e `git diff --check`, se o projeto adotar revisão contínua.
- Registrar explicitamente que a seleção automática de skill não foi comprovada.

## Modelo para futuras entradas

### V-00X — Título da verificação

- Status:
- Data (ISO 8601, quando conhecida):
- Verificação/item:
- Arquivos envolvidos:
- Procedimento executado (comandos, ferramentas, versões):
- Resultado:
- Evidência e localização (caminho, hash, saída salva, link):
- Pendência/próximo passo:

Regras de preenchimento: manter uma entrada por verificação; não usar "Concluída" sem evidência; indicar o que não foi feito em Parcial; indicar próximo passo em Pendente; explicar o motivo em Não realizada.

---

### V-011 — Validação funcional segura da skill `vulnerability-analysis`

- Status: Concluída para leitura, comparação, invocação explícita e análise educacional, com limitações registradas. Validação funcional em ambiente real: Não realizada. Teste ponta a ponta: Pendente.
- Data: 2026-12-16.
- Verificação/item: validação segura da skill `vulnerability-analysis`, incluindo comparação das duas cópias, disponibilidade, carga anterior, invocação explícita e análise educacional da CVE-2021-44228.
- Arquivos envolvidos: `.hermes/skills/vulnerability-analysis/SKILL.md`, `skills/vulnerability-analysis/SKILL.md` e `docs/validation-log.md` (esta entrada). Também foram consultadas fontes oficiais: NVD, CVE.org, blog da ASF e anúncio do Log4j 2.17.1.
- Procedimento executado: leitura prévia do registro; leitura das duas `SKILL.md`; `md5sum` e `diff -q`; `skills_list`; chamada explícita `skill_view(name="vulnerability-analysis")`; consulta à API do NVD, ao CVE.org, ao blog da ASF e ao anúncio do 2.17.1; análise educacional da CVE-2021-44228; avaliação de aderência às oito etapas da skill. Não houve exploração, payload, varredura ou teste contra sistema real. Não houve alteração do log antes desta entrada.
- Resultado: as duas cópias eram idênticas: 112 linhas, 4.048 bytes e MD5 `10908a97982239827f0c6f89296c59f4`; `diff -q` retornou `IDENTICAS`. A skill consta na listagem de skills disponíveis. `skill_view` foi chamado explicitamente e retornou `status: unchanged` e `content_returned: false`, indicando conteúdo inalterado desde a carga anterior. Disponibilidade: confirmada. Carga anterior: confirmada pelo resultado relatado. Invocação explícita: confirmada. Seleção automática: não comprovada; não há log ou evento, e a chamada foi explícita. A análise educacional da CVE-2021-44228 consultou fontes oficiais e avaliou aderência às etapas da skill; não houve exploração, execução de payloads ou testes em sistemas reais. A validação funcional em ambiente real e o teste ponta a ponta permanecem pendentes.
- Evidência e localização: saídas da sessão, não persistidas no repositório: MD5/`diff`, `skills_list`, `skill_view` e as consultas às fontes. Nenhum artefato de evidência foi criado.
- Pendência/próximo passo: validação funcional em ambiente real, se autorizado, e teste ponta a ponta; registrar evidências duráveis e sanitizadas; decidir o versionamento deste arquivo.
- Observação de numeração: o identificador solicitado é V-011; há lacuna entre V-003 e V-011 neste arquivo. Mantido por instrução explícita.

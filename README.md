# 🛡️ Mentor de Vulnerabilidades

**Agente de Inteligência Artificial para aprendizado em cibersegurança e análise de vulnerabilidades.**

O Mentor de Vulnerabilidades é uma adaptação educacional do projeto [DIO Agent](https://github.com/digitalinnovationone/dio-agent), originalmente desenvolvido para a DIO. O foco atual é análise de vulnerabilidades e cibersegurança.

O objetivo é ajudar o usuário a compreender vulnerabilidades, analisar riscos, interpretar evidências e aprender práticas de segurança da informação.

## 🎯 Objetivos

- Aprender fundamentos de segurança da informação.
- Compreender CVE, CWE e CVSS.
- Identificar e analisar vulnerabilidades.
- Praticar em laboratórios controlados.
- Interpretar evidências e resultados de ferramentas.
- Conhecer medidas de correção e mitigação.

## 🧠 Modos de atuação

### Modo Aprendizado

Ensina conceitos, ferramentas e técnicas de segurança com explicações progressivas e exemplos práticos.

### Modo Analista

Auxilia na investigação de CVEs, identificação de versões afetadas, avaliação de impacto, análise de evidências e recomendações de correção.

## 🧩 Skills disponíveis

| Skill | Finalidade | Onde fica | Nativa |
|---|---|---|---|
| Vulnerability Analysis | Análise de vulnerabilidades e CVEs | `skills/vulnerability-analysis/SKILL.md` (documentação) e `.hermes/skills/vulnerability-analysis/SKILL.md` (nativa) | Sim |
| Study Plan | Organização de estudos | `skills/study-plan/SKILL.md` | Não |
| Unblock Challenge | Orientação em desafios técnicos | `skills/unblock-challenge/SKILL.md` | Não |
| Explain Concept | Explicação de conceitos | `skills/explain-concept/SKILL.md` | Não |
| Web Search | Pesquisa de informações atuais | `skills/web-search/SKILL.md` | Não |
| Portfolio Review | Revisão de portfólio | `skills/portfolio-review/SKILL.md` | Não |
| AI Builder Path | Orientação sobre a carreira AI Builder | `skills/ai-builder-path/SKILL.md` | Não |

Apenas Vulnerability Analysis está integrada nativamente no Hermes. As outras seis existem como documentação em `skills/` e são orientadas pelas instruções do projeto.

A autorização para carregar Skills nativas é gerenciada pela configuração local do Hermes, não pelos arquivos deste repositório. Não se presume a existência de um `config.yaml` dentro do projeto.

## 📚 Base de conhecimento

O projeto possui uma base de conhecimento organizada por assunto:

### Segurança da informação

- `agent/knowledge/vulnerability-fundamentals.md`: fundamentos de vulnerabilidades, CVE, CWE, CVSS, tríade CIA, tipos de falhas, mitigação e prevenção.

### Conhecimento educacional DIO

- `agent/knowledge/dio-platform.md`: informações sobre a plataforma DIO.
- `agent/knowledge/learning-experiences.md`: Bootcamps, Formações, Acelerações, Cursos, English4Tech, Desafios de Código, Desafios de Projeto, Desafios Criativos, Lives e Mentorias.

### Documentação complementar

- `docs/glossary.md`: glossário de termos utilizados no projeto.
- `docs/youcom-mcp.md`: guia para conectar o You.com via MCP e utilizar a skill `web-search`.

## 💬 Exemplos de utilização

**Aprendizado:**

Explique a diferença entre CVE, CWE e CVSS com exemplos práticos.

**Análise:**

Quero analisar uma vulnerabilidade. Explique os produtos afetados, o impacto e as possíveis correções.

**Laboratório:**

Oriente uma análise de vulnerabilidades em um laboratório controlado, passo a passo.

## 🔒 SQL Injection (CWE-89)

O projeto inclui um laboratório educativo de SQL Injection (CWE-89), usando SQLite em memória e usuários fictícios.

A versão corrigida de `app.py` utiliza consulta parametrizada:

```python
query = (
    "SELECT id, nome FROM usuarios "
    "WHERE nome = ? AND senha = ?"
)

cursor.execute(query, (usuario, senha))
```

Assim, os valores recebidos são tratados como dados, não como parte do comando SQL.

A versão vulnerável original foi preservada em `app-vulneravel-backup.py`. Esse arquivo é intencionalmente vulnerável e existe apenas para fins didáticos, como referência do exemplo; não deve ser executado ou usado em produção.

A análise completa, com identificação, correção, testes descritos e conclusão, está em [docs/analise-correcao-sql-injection.md](docs/analise-correcao-sql-injection.md).

> O relatório descreve testes realizados localmente com dados fictícios. A validação é limitada aos cenários descritos e não representa uma auditoria completa de segurança. Não há artefato de saída de teste versionado neste repositório.

## 🛠️ Tecnologias

- Hermes Agent.
- Projeto-base (histórico): DIO Agent.
- Markdown.
- Git e GitHub.
- Skills e base de conhecimento especializada.

## 🔐 Segurança e responsabilidade

Projeto de finalidade educacional. Testes devem ocorrer somente em ambientes próprios ou com autorização explícita.

As análises devem utilizar fontes confiáveis e evidências verificáveis. Hipóteses não devem ser apresentadas como vulnerabilidades confirmadas.

## ✅ Implementado

- Skill nativa de análise de vulnerabilidades em `.hermes/skills/vulnerability-analysis/SKILL.md`.
- Cópia documental em `skills/vulnerability-analysis/SKILL.md`, com conteúdo idêntico à versão nativa na última comparação realizada.
- Sete Skills documentadas no `AGENTS.md` e neste arquivo.
- Separação documentada entre Skills nativas do Hermes e Skills exclusivamente documentais.

## ✅ Validação e estado atual

- Skill `vulnerability-analysis` identificada e habilitada no Hermes.
- Acesso às instruções da Skill confirmado por meio do mecanismo `skill_view`.
- Teste funcional realizado: o agente explicou seu processo de identificação e classificação de vulnerabilidades.
- Análise documental da CVE-2017-0144 (MS17-010) realizada, com consulta a fontes oficiais, classificação e recomendações defensivas.
- A análise foi documental: não houve exploração nem testes em sistemas reais.
- Referências cruzadas entre README, AGENTS.md, glossário e documentação You.com/MCP revisadas.

## 🎯 Melhoria escolhida

A melhoria escolhida foi especializar o DIO Agent em análise de vulnerabilidades, transformando-o em um mentor educacional de cibersegurança com maior rigor e contextualização.

Essa especialização usa:

- Skill nativa `vulnerability-analysis`;
- persona direcionada à segurança da informação;
- base de conhecimento especializada;
- processo estruturado de análise, avaliação de riscos, evidências, mitigação e validação.

**Justificativa:** um agente educacional genérico pode explicar conceitos, mas a especialização busca orientar o aprendizado com processo mais consistente: identificar o que é suspeita ou falha, pedir contexto antes de recomendar ações, avaliar impacto, separar identificação estática de validação e exploração, e indicar correções e limitações.

**Benefício esperado:** maior clareza na coleta de contexto, mais cuidado para não presumir vulnerabilidades e uma documentação mais consistente de riscos e próximos passos.

**Limitações:** a especialização não garante precisão, segurança ou superioridade sobre outros modelos; depende da configuração do Hermes, da leitura correta das instruções, do escopo autorizado e da validação adequada. Ela também não substitui experiência, autorização e análise do ambiente real.

## 🚀 Como executar no Hermes

1. Abrir o PowerShell.
2. Navegar até a pasta raiz do clone do projeto. O exemplo abaixo usa `<caminho>` como marcador; substitua pelo caminho real.

   ```text
   cd <caminho>\dio-agent
   ```
3. Executar `hermes`.
4. Verificar se o Hermes reconhece e aplica as instruções do projeto em `AGENTS.md`, sem presumir que ele já o faz.
5. Verificar a disponibilidade da Skill `vulnerability-analysis` com o mecanismo `skill_view`.
6. Explicar que a Skill nativa está em `.hermes/skills/vulnerability-analysis/SKILL.md`; a cópia documental está em `skills/vulnerability-analysis/SKILL.md`.
7. Exemplo de solicitação: “Quero analisar uma vulnerabilidade em um arquivo educativo de SQL Injection. Faça uma análise estática, sem executar o arquivo, e me explique a classificação, o impacto e a correção.”

**Observações importantes:**

- Não há comandos de instalação, autenticação ou configuração nesta documentação.
- A etapa de confiança do diretório pode depender da versão instalada do Hermes. A sintaxe deve ser conferida na ajuda da própria CLI e na documentação oficial; não presuma um comando específico.
- A disponibilidade de uma Skill via `skill_view` não prova seleção automática. A leitura explícita é diferente do carregamento automático.
- Não presuma que o projeto está autorizado ou que a Skill será carregada automaticamente sem evidência.
- A confiança do projeto é configurada no Hermes, não nos arquivos do repositório.

### Evidências desta etapa

Os registros abaixo estão em links relativos:

- [Evidência 1 — Análise estática de SQL Injection](docs/evidencias/01-analise-estatica-sql-injection.md)
- [Evidência 2 — Cenário inicial de servidor Ubuntu](docs/evidencias/02-cenario-servidor-ubuntu.md)
- [Evidência 3 — Comparação Mentor × chat genérico](docs/evidencias/03-comparacao-mentor-chat-generico.md)

### Evidências visuais

As capturas de tela complementam os registros documentais e demonstram as etapas realizadas.

**Evidência 1 — Análise estática de SQL Injection**
- [Identificação da vulnerabilidade](docs/evidencias/evidencia-01a-sqli-identificacao.png)
- [Análise técnica](docs/evidencias/evidencia-01b-sqli-analise-tecnica.png)

**Evidência 2 — Cenário de servidor Ubuntu**
- [Análise inicial e levantamento de contexto](docs/evidencias/evidencia-02a-cenario-servidor-ubuntu.png)

**Evidência 3 — Comparação com chat genérico**
- [Resposta do Mentor de Vulnerabilidades](docs/evidencias/evidencia-03a-comparacao-resposta-mentor.png)
- [Resposta genérica simulada](docs/evidencias/evidencia-03b-comparacao-chat-generico.png)

**Documentação e validação do projeto**
- [Registros documentais](docs/evidencias/evidencia-04-documentacao-registros.png)
- [Ajustes na documentação](docs/evidencias/evidencia-05-ajustes-documentacao.png)
- [Status do Git](docs/evidencias/evidencia-06-status-git.png)
- [Listagem dos arquivos de evidência](docs/evidencias/evidencia-07-listagem-arquivos.png)
- [Referências das evidências no README](docs/evidencias/evidencia-08-referencias-readme.png)
- [Conferência final dos arquivos](docs/evidencias/evidencia-09-conferencia-arquivos.png)

## 📌 Melhorias futuras

- Ampliar a base de conhecimento, conforme necessidade.
- Realizar testes práticos em laboratório próprio ou autorizado.

## 🙏 Créditos

Adaptação educacional baseada no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da Digital Innovation One.

Projeto desenvolvido para aprendizado prático em cibersegurança.

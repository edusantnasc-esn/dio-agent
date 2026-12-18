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

## 📌 Melhorias futuras

- Ampliar a base de conhecimento, conforme necessidade.
- Realizar testes práticos em laboratório próprio ou autorizado.

## 🙏 Créditos

Adaptação educacional baseada no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da Digital Innovation One.

Projeto desenvolvido para aprendizado prático em cibersegurança.
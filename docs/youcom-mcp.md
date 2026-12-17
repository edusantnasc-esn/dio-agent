# Conectar a busca do You.com (MCP)

A skill `web-search` usa a busca na web do seu harness. **Se o seu harness já pesquisa na web, você não precisa deste guia.** Ele serve para quem usa um harness sem busca própria: aí a busca do **You.com** entra por um servidor **MCP** (um jeito padrão de conectar ferramentas ao agente, explicado no [Glossário](glossary.md)), que oferece a ferramenta `you-search` sem que o agente precise rodar nenhum script.

Depois da conexão, a ferramenta fica disponível nas sessões e nos projetos abrangidos pela configuração do harness.

## Opção gratuita para estudantes: sem chave e sem OAuth

O You.com oferece um endpoint gratuito para experimentar, **sem chave de API e sem OAuth**:

```
https://api.you.com/mcp/free
```

Esse endpoint força o perfil gratuito e expõe três ferramentas: `you-search` (busca na web e notícias), `you-extract` (extração de uma página ou PDF) e `you-discover` (auxilia na descoberta da API, do servidor MCP ou do SDK adequado ao projeto). O limite documentado é de 100 consultas por dia.

No perfil gratuito, a ferramenta `you-extract` aceita somente a URL como parâmetro; opções adicionais de extração exigem autenticação por API key.

É indicado para experimentação e dúvidas de estudo; para uso além da avaliação, a documentação orienta API key ou OAuth 2.1.

Na busca, `language` e `country` são parâmetros host-only: não são definidos pelo modelo na conversa, e sim aplicados fora dele (por exemplo, em `_meta` ou headers `X-Search-*` no host). A recência da busca é controlada por `freshness`, não por um filtro direto de data.

## Como conectar no seu harness

O passo exato depende do harness. A ideia é sempre a mesma: registrar o endpoint acima como um servidor MCP.

### Claude Code

No terminal:

```bash
claude mcp add --transport http you-com "https://api.you.com/mcp/free"
```

Este comando usa a sintaxe documentada para servidores HTTP remotos: `claude mcp add --transport http <name> <url>`. Ele registra o servidor no perfil gratuito, sem chave de API. Para configuração manual ou outros clientes, consulte a documentação oficial de MCP do Claude Code (https://code.claude.com/docs/en/mcp).

### Google Antigravity / outros harnesses

Procure a configuração de **MCP servers** do harness e adicione um servidor HTTP apontando para `https://api.you.com/mcp/free`. A documentação oficial do harness mostra onde fica essa configuração.

## Como saber que funcionou

Depois de conectar, as ferramentas do perfil aparecem na lista de ferramentas do agente. No perfil gratuito, são `you-search`, `you-extract` e `you-discover`. Peça algo atual, como *"qual a versão estável do Node hoje?"*, e veja se o agente pesquisa e responde citando fontes. Se o agente pesquisar e apresentar fontes, a conexão MCP e a ferramenta de busca estão funcionando. Isso não comprova, por si só, que a skill `web-search` foi carregada ou utilizada. Essa disponibilidade deve ser verificada separadamente.

## Precisa de mais recursos?

O perfil `/mcp/free` é keyless e não usa OAuth. Para uso além da avaliação, a documentação orienta API key ou OAuth 2.1:

- API key: envie `Authorization: Bearer <YDC_API_KEY>`; mantenha a chave em variável de ambiente (`YDC_API_KEY`), nunca hardcoded.
- OAuth 2.1: um cliente que implementa MCP Authorization pode conectar sem chave colada, iniciando o fluxo automaticamente; o OAuth só está disponível no servidor HTTP, não no pacote local.

Uma chave de API ou OAuth libera mais capacidades do que o perfil gratuito (por exemplo, parâmetros extras de extração e outras ferramentas), mas os tiers e limites específicos não estão definidos nas páginas consultadas; consulte a documentação oficial para o passo a passo atualizado:

- Plataforma e chaves: https://you.com/platform/api-keys
- Documentação da API/MCP: https://you.com/docs

> Segurança: se um dia você usar uma chave de API, ela é pessoal. Mantenha-a apenas em variável de ambiente (por exemplo `YDC_API_KEY`), nunca dentro de arquivos versionados nem em commits. Se ela vazar, gere uma nova em https://you.com/platform/api-keys.

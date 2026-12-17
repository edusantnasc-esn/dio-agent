# Skills do Mentor de Vulnerabilidades

## O que é uma skill

Uma skill é um guia passo a passo que ensina o agente a executar uma tarefa específica. Em vez de deixar o agente improvisar, a skill fornece um processo claro a seguir.

Cada skill fica em uma pasta com um arquivo `SKILL.md`, seguindo o padrão aberto de skills para agentes.

O registro de uma skill no `AGENTS.md` documenta sua finalidade e orienta quando ela deve ser utilizada. Entretanto, esse registro, sozinho, não habilita uma skill nativa no Hermes.

## Onde as skills ficam

Existem dois tipos de armazenamento neste projeto:

- `skills/` — diretório de documentação do projeto. Contém skills de referência, catalogadas neste README e na seção Skills do `AGENTS.md`. Essas skills orientam o agente por meio das instruções do projeto, mas não são descobertas automaticamente como skills nativas pelo Hermes.
- `.hermes/skills/` — diretório de skills nativas. É o local utilizado pelo Hermes para descobrir e carregar skills do projeto, quando o diretório está autorizado e a skill está disponível.

Nesta versão, apenas `vulnerability-analysis` está integrada nativamente:

`.hermes/skills/vulnerability-analysis/SKILL.md

A mesma skill também possui uma cópia documental em skills/vulnerability-analysis/SKILL.md, mantida para consulta e documentação do projeto. A cópia em .hermes/skills/ é a utilizada pelo mecanismo nativo do Hermes.`

As outras seis skills — `study-plan`, `unblock-challenge`, `explain-concept`, `web-search`, `portfolio-review` e `ai-builder-path` — estão disponíveis apenas como documentação em `skills/`.

O registro no `AGENTS.md` permite que o agente consulte a documentação e reconheça quando uma skill deve ser utilizada. Isso não transforma uma skill documental em uma skill nativa.

## Como criar uma skill documental

1. Crie uma pasta dentro de `skills/` com um nome curto em inglês.
2. Adicione um arquivo `SKILL.md` com o cabeçalho contendo `name` e `description`, seguido das instruções e do processo passo a passo.
3. Registre a nova skill na seção correspondente do `AGENTS.md`, explicando quando ela deve ser utilizada.
4. Atualize a tabela de skills do `README.md` da raiz do repositório para que o estudante saiba que ela existe e onde encontrar sua documentação.
5. Confira se as referências e os caminhos estão corretos.

Uma skill criada somente em `skills/` permanece documental. Ela não passa a ser descoberta pelo Hermes como skill nativa apenas por estar registrada no `AGENTS.md` ou neste README.

## Como criar uma skill nativa do Hermes

1. Crie uma pasta dentro de `.hermes/skills/` com um nome curto em inglês.
2. Adicione um arquivo `SKILL.md` com o cabeçalho contendo `name` (igual ao nome da pasta) e `description` (indicando quando a skill deve ser utilizada), seguido do processo passo a passo.
3. Registre a skill na tabela da seção Skills do `AGENTS.md` e na tabela de skills do `README.md` da raiz do repositório. Esses registros mantêm a documentação do projeto consistente.
4. Verifique se o projeto está autorizado a carregar skills nativas. O comando documentado pelo Hermes para autorizar um projeto é `hermes skills trust`, executado a partir da raiz do repositório ou com o caminho do projeto, conforme a versão instalada.
5. Valide a descoberta da skill com `skill_view` ou com o mecanismo de inspeção disponível na versão instalada do Hermes. Confira se o diretório identificado corresponde a `.hermes/skills/<nome>/` e se o conteúdo está disponível.

A confiança do projeto é mantida na configuração do Hermes, não nos arquivos do repositório. Portanto, não presuma que exista um `config.yaml` dentro do projeto: confirme o local e o estado da configuração efetivamente utilizada pela instalação.

Se a skill não for encontrada, confira o caminho, o nome da pasta, o cabeçalho do `SKILL.md` e a autorização do projeto.

## Como o agente utiliza as skills

O estudante não precisa necessariamente chamar uma skill pelo nome.

O agente pode identificar a necessidade e consultar as instruções adequadas:

- Skills nativas: podem ser descobertas e carregadas pelo mecanismo de skills do Hermes, quando disponíveis.
- Skills documentais: são orientadas pelas referências e instruções presentes no `AGENTS.md` e nos arquivos do projeto.

A seleção e o carregamento dependem do harness, da configuração e dos recursos disponíveis na instalação. Não se deve presumir seleção automática sem evidência de execução.

Por exemplo, diante de uma solicitação de análise de vulnerabilidade ou de uma CVE, o agente deve consultar as instruções de `vulnerability-analysis`.

## Catálogo de skills

A lista de skills do projeto, com sua finalidade e localização, deve permanecer atualizada na seção Skills do `AGENTS.md` e neste README.

Mantenha cada skill curta e direta. Como o conteúdo é consultado pelo agente durante o trabalho, instruções objetivas facilitam a leitura e evitam consumo desnecessário de contexto.
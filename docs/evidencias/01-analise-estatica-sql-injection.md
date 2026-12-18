# Evidência 1 — Análise estática de SQL Injection em `app-vulneravel-backup.py`

- Data: 2026-12-18.
- Tipo: registro textual resumido de análise estática.
- Fonte: resposta observada nesta sessão, com a Skill `vulnerability-analysis` do projeto.
- Limitação: este documento não é transcrição integral e não substitui a resposta original. Não há artefato de saída, print ou log de execução.

## 1. Contexto e escopo

O Hermes analisou `app-vulneravel-backup.py`, um exemplo educativo intencionalmente vulnerável. A análise foi estática: o arquivo foi lido e comparado com `app.py`, mas não foi executado.

Durante a análise, não foi executado o backup, não foi executado `app.py`, não foi realizado teste de execução, não houve exploração e nenhum arquivo do projeto foi alterado. O registro abaixo foi criado depois, apenas para documentar a resposta observada.

## 2. Skill utilizada

- A Skill `vulnerability-analysis` estava disponível no projeto.
- O Hermes confirmou a disponibilidade e leu explicitamente o conteúdo de `skills/vulnerability-analysis/SKILL.md`.
- A cópia nativa em `.hermes/skills/vulnerability-analysis/SKILL.md` foi considerada. As duas cópias têm 112 linhas, 4.048 bytes e MD5 idêntico `10908a97982239827f0c6f89296c59f4`.
- Disponibilidade e leitura explícita não equivalem a seleção automática. A evidência registrada é de leitura/consulta explícita, não de carregamento automático.

## 3. Falha identificada

A falha está na função `realizar_login()`, nas linhas aproximadamente 51 a 57:

```python
# EXEMPLO INTENCIONALMENTE VULNERÁVEL:
query = (
    "SELECT id, nome FROM usuarios "
    f"WHERE nome = '{usuario}' AND senha = '{senha}'"
)

cursor.execute(query)
```

O trecho usa interpolação de f-string para inserir `usuario` e `senha` diretamente na instrução SQL. A chamada `cursor.execute(query)` recebe apenas a string, sem parâmetros vinculados. A consulta de login, portanto, não separa dados de comando SQL.

O schema e os inserts de usuários no arquivo usam placeholders, mas isso não corrige a consulta de login.

## 4. Classificação

**CWE-89 — Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection').**

A classificação se aplica porque os elementos especiais da entrada do usuário não são neutralizados antes de serem colocados na instrução SQL. A entrada pode alterar a estrutura do comando, e o banco pode interpretar parte dela como SQL, e não apenas como dado.

Não há um CVE específico para este exemplo; é um padrão de código aplicado a um laboratório fictício.

## 5. Impacto potencial

- **Confidencialidade:** possível bypass de autenticação e acesso a um registro sem a senha correta. A consulta seleciona apenas `id` e `nome`, e os dados são fictícios; em uma aplicação real, o impacto poderia ser maior dependendo do que a consulta e a sessão acessassem.
- **Integridade:** possível ação não autorizada como outro usuário se a aplicação, após o login, permitir escritas ou ações privilegiadas. A consulta atual é um `SELECT`; não há alteração de dados demonstrável.
- **Disponibilidade:** a consulta é um `SELECT`; uma entrada maliciosa poderia causar erros ou uso excessivo de recursos em uma aplicação real, mas isso depende do banco, do driver e da entrada. Não há demonstração de indisponibilidade. O banco é em memória e os dados são fictícios.

Não foi atribuída pontuação CVSS, pois não há metadados de versão, exposição e ambiente para uma avaliação fundamentada.

## 6. Exemplo conceitual de exploração

O exemplo abaixo é ilustrativo e **não foi executado**. Ele serve apenas para mostrar o mecanismo.

Suponha entrada de usuário:

```text
' OR '1'='1' --
```

e uma senha qualquer. A f-string poderia produzir conceptualmente:

```sql
SELECT id, nome FROM usuarios
WHERE nome = '' OR '1'='1' --' AND senha = 'qualquer'
```

O `--` inicia um comentário no SQL, podendo comentar o restante da consulta, incluindo a verificação de senha. A condição `'1'='1'` pode tornar o `WHERE` verdadeiro, e `fetchone()` pode retornar a primeira linha disponível. A aplicação poderia então imprimir um login realizado para o usuário retornado.

Condições necessárias para esse comportamento: a entrada chega diretamente à consulta, sem parametrização; o banco/driver suporta a sintaxe de comentário usada; a aplicação trata qualquer retorno como sucesso de login; e o banco retorna ao menos uma linha. O comportamento depende do dialecto SQL, do driver e da implementação. Não há validação empírica.

## 7. Correção recomendada

Correção mínima com consulta parametrizada:

```python
query = (
    "SELECT id, nome FROM usuarios "
    "WHERE nome = ? AND senha = ?"
)

cursor.execute(query, (usuario, senha))
```

Os placeholders `?` e a tupla `(usuario, senha)` separam o comando SQL dos dados. O driver vincula os valores como dados, e entradas com aspas, comentários ou outros elementos especiais não alteram a estrutura da consulta.

Essa é a correção presente em `app.py`. A parametrização resolve a injeção SQL nesta consulta, mas não resolve a armazenamento de senhas em texto claro. Em produção, seria necessário hash de senha adequado, mensagens de erro genéricas, limite de tentativas e permissões mínimas.

## 8. Comparação com `app.py`

- `app-vulneravel-backup.py`: mantém a consulta vulnerável com f-string e `cursor.execute(query)`.
- `app.py`: contém `"WHERE nome = ? AND senha = ?"` e `cursor.execute(query, (usuario, senha))`.
- Os dois arquivos compartilham a estrutura básica do laboratório e os inserts parametrizados; a diferença principal está na consulta de login, nos comentários/docstring e nos prints que identificam o exemplo.
- O backup é referência didática e intencionalmente vulnerável; não deve ser executado ou usado em produção.
- `app.py` é a versão corrigida para o exemplo de prevenção.

## 9. Questão separada: senha em texto claro

O laboratório armazena senhas em texto claro nos dois arquivos. Isso é uma questão de segurança separada da SQL Injection. A correção com consulta parametrizada não corrige o armazenamento de senhas; para uma aplicação real seria necessário usar hash de senha adequado.

## 10. Identificação, validação e exploração

- **Identificação estática:** confirmada pela leitura do código. A concatenação e a chamada sem parâmetros são visíveis.
- **Validação por execução:** não realizada. Não executei `app-vulneravel-backup.py`, nem `app.py`, nem testei entradas.
- **Exploração:** não realizada. O exemplo conceitual não foi executado.
- **Status:** a vulnerabilidade é reconhecida na análise estática; a exploração e a validação funcional permanecem não realizadas.

## 11. Limitações

- Análise somente estática; sem execução, payload, varredura ou teste em sistema real.
- Banco em memória, usuários e senhas fictícios.
- Comportamento do exemplo conceitual depende de dialecto SQL, driver e sintaxe de comentários.
- Não avaliei consultas empilhadas, permissões do banco ou capacidades extras do driver.
- Não há artefato de saída, print ou transcrição integral.
- O registro é um resumo da resposta observada, não uma transcrição completa.

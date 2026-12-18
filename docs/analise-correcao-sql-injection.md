# Análise e correção de SQL Injection (CWE-89)

## 1. Objetivo

Documentar a identificação, correção e validação de uma vulnerabilidade de SQL Injection no laboratório educativo do projeto Mentor de Vulnerabilidades.

Os testes foram realizados localmente, utilizando Python e SQLite em memória, com dados fictícios.

## 2. Identificação da vulnerabilidade

O arquivo `app-vulneravel-backup.py` preserva a versão original do laboratório.

Na função `realizar_login()`, os valores de usuário e senha eram inseridos diretamente na consulta SQL por meio de interpolação de strings.

Esse comportamento caracteriza uma vulnerabilidade de SQL Injection, classificada como CWE-89.

### Trecho vulnerável

```python
query = (
    "SELECT id, nome FROM usuarios "
    f"WHERE nome = '{usuario}' AND senha = '{senha}'"
)

cursor.execute(query)
```

### Risco identificado

Entradas fornecidas pelo usuário poderiam modificar a lógica da instrução SQL, permitindo tentativas de autenticação indevida.

## 3. Correção implementada

O arquivo `app.py` foi atualizado para utilizar consultas parametrizadas.

### Trecho corrigido

```python
query = (
    "SELECT id, nome FROM usuarios "
    "WHERE nome = ? AND senha = ?"
)

cursor.execute(query, (usuario, senha))
```

Com a parametrização, os valores são enviados separadamente da instrução SQL e tratados como dados, não como comandos.

## 4. Testes realizados

Os testes foram executados localmente por meio do comando:

```powershell
py .\app.py
```

| Teste | Entrada | Resultado |
|---|---|---|
| Login válido | admin / senha123 | Login realizado |
| Senha incorreta | admin / senhaerrada | Acesso rejeitado |
| Tentativa de SQL Injection | `' OR '1'='1' --` / qualquer | Acesso rejeitado |

### Resultados observados

**Teste 1 — Login válido**

A aplicação realizou o login do usuário fictício `admin`.

**Teste 2 — Credenciais inválidas**

A aplicação apresentou a mensagem `Usuário ou senha inválidos.`

**Teste 3 — Tentativa de SQL Injection**

A entrada foi tratada como texto e a aplicação apresentou `Usuário ou senha inválidos.`

Os três cenários apresentaram os resultados esperados.

## 5. Conclusão

A correção substituiu a interpolação direta de dados na consulta SQL pelo uso de parâmetros.

Os testes realizados demonstraram que o login legítimo continua funcionando e que a entrada utilizada na tentativa de SQL Injection não conseguiu alterar a lógica da consulta.

A validação está limitada aos cenários testados e não representa uma auditoria completa de segurança.

## 6. Arquivos relacionados

- `app.py`: aplicação com consulta parametrizada.
- `app-vulneravel-backup.py`: cópia local da versão vulnerável utilizada como referência.
- `docs/analise-correcao-sql-injection.md`: este relatório.

## 7. Ambiente utilizado

- Sistema operacional: Windows.
- Linguagem: Python.
- Banco de dados: SQLite em memória.
- Classificação: CWE-89 — Improper Neutralization of Special Elements used in an SQL Command.
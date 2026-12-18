"""
Exemplo educativo de SQL Injection (CWE-89).

A consulta de login abaixo é intencionalmente vulnerável:
os dados recebidos são concatenados diretamente ao comando SQL.

Use somente em ambiente local de estudo, com dados fictícios.
Não utilize este padrão em aplicações reais.
"""

import sqlite3


def criar_banco():
    """Cria um banco em memória e cadastra usuários fictícios."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            senha TEXT NOT NULL
        )
    """)

    usuarios = [
        ("admin", "senha123"),
        ("aluno", "teste123"),
    ]

    cursor.executemany(
        "INSERT INTO usuarios (nome, senha) VALUES (?, ?)",
        usuarios
    )

    conn.commit()
    return conn


def realizar_login(conn, usuario, senha):
    """
    Demonstra uma consulta vulnerável a SQL Injection.

    VULNERABILIDADE:
    A concatenação dos valores recebidos permite que entradas
    sejam interpretadas como parte da instrução SQL.
    """
    cursor = conn.cursor()

    # EXEMPLO INTENCIONALMENTE VULNERÁVEL:
    query = (
        "SELECT id, nome FROM usuarios "
        f"WHERE nome = '{usuario}' AND senha = '{senha}'"
    )

    cursor.execute(query)
    resultado = cursor.fetchone()

    if resultado:
        print(f"Login realizado para o usuário: {resultado[1]}")
    else:
        print("Usuário ou senha inválidos.")


def main():
    conn = criar_banco()

    print("=== Laboratório educativo: SQL Injection ===")
    print("Usuários fictícios disponíveis para estudo.")
    print("Este exemplo contém uma consulta SQL intencionalmente vulnerável.\n")

    usuario = input("Usuário: ")
    senha = input("Senha: ")

    realizar_login(conn, usuario, senha)

    conn.close()


if __name__ == "__main__":
    main()

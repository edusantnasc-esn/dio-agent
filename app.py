"""
Exemplo educativo de prevenção contra SQL Injection (CWE-89).

A consulta de login utiliza parâmetros SQL para impedir
que os dados recebidos sejam interpretados como comandos.

Use somente em ambiente local de estudo, com dados fictícios.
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
    Realiza login com consulta parametrizada.

    PREVENÇÃO:
    Os valores recebidos são enviados separadamente da instrução SQL.
    Assim, entradas não são interpretadas como parte do comando.
    """
    cursor = conn.cursor()

    query = (
        "SELECT id, nome FROM usuarios "
        "WHERE nome = ? AND senha = ?"
    )

    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone()

    if resultado:
        print(f"Login realizado para o usuário: {resultado[1]}")
    else:
        print("Usuário ou senha inválidos.")


def main():
    conn = criar_banco()

    print("=== Laboratório educativo: prevenção de SQL Injection ===")
    print("Usuários fictícios disponíveis para estudo.")
    print("Este exemplo utiliza consultas SQL parametrizadas.\n")

    usuario = input("Usuário: ")
    senha = input("Senha: ")

    realizar_login(conn, usuario, senha)

    conn.close()


if __name__ == "__main__":
    main()

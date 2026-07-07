import sqlite3

banco = sqlite3.connect("banco.db")
cursor = banco.cursor()

nome = input("Digite seu nome: ")
senha = input("Digite sua senha: ")

cursor.execute("""
SELECT * FROM usuarios
WHERE nome = ? AND senha = ?
""", (nome, senha))

usuario = cursor.fetchone()

if usuario:
    print("Login realizado com sucesso!")
    print(f"Bem-vindo {usuario[1]}")
    print(f"Sua conta é: {usuario[3]}")
    print(f"Seu saldo é: R$ {usuario[4]:.2f}")
else:
    print("Nome ou senha incorretos")

banco.close()
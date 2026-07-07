import sqlite3

banco = sqlite3.connect("banco.db")
cursor = banco.cursor()

cursor.execute("SELECT * FROM usuarios")

dados = cursor.fetchall()

print("Quantidade de usuários cadastrados:", len(dados))

for usuario in dados:
    print("--------------------")
    print("ID:", usuario[0])
    print("Nome:", usuario[1])
    print("Senha:", usuario[2])
    print("Conta:", usuario[3])
    print("Saldo:", usuario[4])

banco.close()
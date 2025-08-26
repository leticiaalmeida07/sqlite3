import sqlite3

banco = sqlite3.connect('banco.db')

cursor = banco.cursor()

cursor.execute("CREATE TABLE pessoas (nome_do_produto text, quantidade integer, cpf integer, validade date, preço integer) ")

cursor.execute("INSERT INTO pessoas VALUES('microvlar',2,1235467801,'12/03/26',12.00) ")

banco.commit()

cursor.execute("SELECT * FROM pessoas")
print(cursor.fetchall())
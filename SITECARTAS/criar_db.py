import sqlite3

db = sqlite3.connect("database.db")

cursor = db.cursor()

cursor.execute("""
CREATE TABLE users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT,
email TEXT,
senha TEXT
)
""")

cursor.execute("""
CREATE TABLE cartas(
id INTEGER PRIMARY KEY AUTOINCREMENT,
user INTEGER,
texto TEXT,
data TEXT
)
""")

db.commit()

print("Banco de dados criado com sucesso.")
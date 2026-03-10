import sqlite3

def criar_banco():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS produto(
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nome TEXT NOT NULL,
                        preco REAL NOT NULL
                    )""")
    conn.commit()
    conn.close()

if __name__ == '__main__':
    criar_banco()
    print("Banco criado com sucesso!")
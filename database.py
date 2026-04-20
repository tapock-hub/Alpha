import sqlite3

conn = sqlite3.connect("business.db")
cursor = conn.cursor()

# Таблица клиентов
cursor.execute("""
CREATE TABLE IF NOT EXISTS clients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    date TEXT,
    time TEXT
)
""")

# Таблица финансов
cursor.execute("""
CREATE TABLE IF NOT EXISTS finance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    type TEXT
)
""")

conn.commit()
conn.close()

def add_client(name, date, time):
    conn = sqlite3.connect("business.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO clients (name, date, time) VALUES (?, ?, ?)",
        (name, date, time)
    )

    conn.commit()
    conn.close()


def get_clients():
    conn = sqlite3.connect("business.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM clients")
    data = cursor.fetchall()

    conn.close()
    return data
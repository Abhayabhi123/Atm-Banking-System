import sqlite3

conn = sqlite3.connect("atm.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        balance REAL DEFAULT 0
    )
''')

def insert_demo_user():
    try:
        cursor.execute("INSERT INTO users (username, password, balance) VALUES (?, ?, ?)", 
                       ("123456", "pass123", 1000.0))
        conn.commit()
    except sqlite3.IntegrityError:
        pass

insert_demo_user()

def sql_data():
    return conn, cursor

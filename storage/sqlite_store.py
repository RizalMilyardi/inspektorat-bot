import sqlite3
DB = "botdata.db"

def init():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        kategori TEXT,
        nama TEXT,
        detail TEXT,
        timestamp TEXT
    )""")
    conn.commit()
    conn.close()

def insert(record):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("INSERT INTO records (user_id,kategori,nama,detail,timestamp) VALUES (?, ?, ?, ?, ?)", record)
    conn.commit()
    conn.close()
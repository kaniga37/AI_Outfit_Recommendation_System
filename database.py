import sqlite3

conn = sqlite3.connect("fashion.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    gender TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")
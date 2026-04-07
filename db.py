import sqlite3

conn=sqlite3.connect("voting.db")
cursor=conn.cursor()

cursor.execute("""
            CREATE TABLE IF NOT EXISTS users(
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT,
                password TEXT,
                voted INTEGER DEFAULT 0
            )
            """)

cursor.execute("""
            CREATE TABLE IF NOT EXISTS votes(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                candidate TEXT,
                fraud INTEGER
            )
            
            """)

conn.commit()
conn.close()
print("Database Ready!!!")
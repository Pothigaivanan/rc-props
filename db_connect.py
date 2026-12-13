import sqlite3

connection = sqlite3.connect("rcpropstudio.db")
cursor = connection.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS rc_props(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    theme_name TEXT NOT NULL UNIQUE,
    category TEXT NOT NULL,
    price INTEGER NOT NULL,
    is_available BOOLEAN DEFAULT 1
    )
"""
)

connection.commit()
connection.close()
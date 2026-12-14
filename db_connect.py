import sqlite3

def create_table():
    try:
        with sqlite3.connect("rcpropstudio.db") as connection:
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
    except Exception as e:
        raise
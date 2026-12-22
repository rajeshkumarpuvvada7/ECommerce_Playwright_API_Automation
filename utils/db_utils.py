import sqlite3


class Database:

    def __init__(self, db_name="test_database.db"):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()

    def create_table(self):

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT,
                email TEXT
            )
        """)

        self.connection.commit()

    def insert_user(self, user_id, name, email):

        self.cursor.execute(
            "INSERT OR REPLACE INTO users (id, name, email) VALUES (?, ?, ?)",
            (user_id, name, email)
        )

        self.connection.commit()

    def get_user(self, user_id):

        self.cursor.execute(
            "SELECT id, name, email FROM users WHERE id = ?",
            (user_id,)
        )

        return self.cursor.fetchone()

    def close(self):
        self.connection.close()
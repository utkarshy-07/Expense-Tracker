"""Database connection and schema setup."""
import sqlite3


class Database:
    def __init__(self, db_name='expenses.db'):
        self.db_name = db_name
        self.conn = sqlite3.connect(self.db_name)
        self._create_table()

    def _create_table(self):
        query = '''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL
        )
        '''
        self.conn.execute(query)
        self.conn.commit()

    def close(self):
        self.conn.close()

    # Allow use as a context manager: `with Database() as db:`
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

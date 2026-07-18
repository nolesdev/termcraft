import sqlite3
import os

class SessionManager:
    def __init__(self, db_path="~/.termcraft.db"):
        self.db_path = os.path.expanduser(db_path)
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS workspaces
                     (id INTEGER PRIMARY KEY, name TEXT UNIQUE)''')
        conn.commit()
        conn.close()

    def create_workspace(self, name):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        try:
            c.execute("INSERT INTO workspaces (name) VALUES (?)", (name,))
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()

    def list_workspaces(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("SELECT name FROM workspaces")
        workspaces = [row[0] for row in c.fetchall()]
        conn.close()
        return workspaces

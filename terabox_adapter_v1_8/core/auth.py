import sqlite3
import time
from core.config import Config
from core.logging import logger

class AuthManager:
    def __init__(self):
        self.conn = sqlite3.connect(Config.DB_PATH, check_same_thread=False)
        self.conn.execute("CREATE TABLE IF NOT EXISTS token (access TEXT, expiry REAL)")
        self.conn.commit()

    def authenticate(self):
        logger.info("TeraBox authenticate stub")
        token = "dummy_token"
        expiry = time.time() + 3600
        self.conn.execute("DELETE FROM token")
        self.conn.execute("INSERT INTO token VALUES (?,?)", (token, expiry))
        self.conn.commit()

    def get_token(self):
        row = self.conn.execute("SELECT access, expiry FROM token").fetchone()
        if not row or time.time() >= row[1]:
            self.authenticate()
            return self.get_token()
        return row[0]

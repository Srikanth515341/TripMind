import sqlite3
import time
from typing import Optional

class Cache:
    def __init__(self, path: str):
        self.path = path
        self._ensure()

    def _ensure(self) -> None:
        with sqlite3.connect(self.path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS cache (
                  query TEXT PRIMARY KEY,
                  answer TEXT NOT NULL,
                  ts INTEGER NOT NULL
                )
                """
            )
            conn.commit()

    def get(self, query: str, ttl_seconds: int) -> Optional[str]:
        now = int(time.time())
        with sqlite3.connect(self.path) as conn:
            cur = conn.execute("SELECT answer, ts FROM cache WHERE query = ?", (query,))
            row = cur.fetchone()
            if not row:
                return None
            answer, ts = row
            if now - ts <= ttl_seconds:
                return answer
            return None  # stale

    def get_stale(self, query: str) -> Optional[str]:
        with sqlite3.connect(self.path) as conn:
            cur = conn.execute("SELECT answer FROM cache WHERE query = ?", (query,))
            row = cur.fetchone()
            return row[0] if row else None

    def set(self, query: str, answer: str) -> None:
        now = int(time.time())
        with sqlite3.connect(self.path) as conn:
            conn.execute(
                "INSERT INTO cache(query, answer, ts) VALUES(?,?,?) "
                "ON CONFLICT(query) DO UPDATE SET answer=excluded.answer, ts=excluded.ts",
                (query, answer, now),
            )
            conn.commit()

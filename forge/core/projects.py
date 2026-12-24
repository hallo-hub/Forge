import sqlite3
from contextlib import closing
from pathlib import Path


class ProjectStore:
    def __init__(self, db: Path):
        self.db = Path(db)
        self.db.parent.mkdir(parents=True, exist_ok=True)
        self._run("CREATE TABLE IF NOT EXISTS projects(path TEXT PRIMARY KEY, name TEXT NOT NULL)")

    def _run(self, sql, args=()):
        with closing(sqlite3.connect(self.db)) as con, con:
            return con.execute(sql, args).fetchall()

    def add(self, path):
        path = Path(path).resolve()
        self._run("INSERT OR REPLACE INTO projects VALUES(?,?)", (str(path), path.name))

    def remove(self, path):
        self._run("DELETE FROM projects WHERE path=?", (str(path),))

    def all(self):
        return self._run("SELECT name, path FROM projects ORDER BY name")

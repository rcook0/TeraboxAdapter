import sqlite3
from core.config import Config

SCHEMA = [
'''CREATE TABLE IF NOT EXISTS objects (
    id TEXT PRIMARY KEY, name TEXT, source TEXT, path TEXT, hash TEXT, mtime REAL,
    kind TEXT DEFAULT 'file', size INTEGER DEFAULT 0, updated_at TEXT DEFAULT ''
)''',
'''CREATE TABLE IF NOT EXISTS global_objects (
    global_id TEXT PRIMARY KEY, canonical_name TEXT, created_at REAL
)''',
'''CREATE TABLE IF NOT EXISTS mappings (
    global_id TEXT, object_id TEXT, source TEXT, UNIQUE(global_id, object_id)
)''',
'''CREATE TABLE IF NOT EXISTS decisions (
    id INTEGER PRIMARY KEY AUTOINCREMENT, global_id TEXT, action TEXT,
    source TEXT, target TEXT, status TEXT DEFAULT 'planned', created_at REAL
)''',
'''CREATE TABLE IF NOT EXISTS journal (
    id INTEGER PRIMARY KEY AUTOINCREMENT, ts REAL, action TEXT, details TEXT
)''',
'''CREATE TABLE IF NOT EXISTS scan_state (
    source TEXT PRIMARY KEY, last_scan REAL, object_count INTEGER, status TEXT
)''',
'''CREATE TABLE IF NOT EXISTS policies (name TEXT PRIMARY KEY, payload TEXT)'''
]

def get_db():
    conn = sqlite3.connect(Config.DB_PATH)
    conn.row_factory = sqlite3.Row
    for stmt in SCHEMA:
        conn.execute(stmt)
    conn.commit()
    return conn

def upsert_object(obj):
    db = get_db()
    db.execute(
        '''REPLACE INTO objects
           (id,name,source,path,hash,mtime,kind,size,updated_at)
           VALUES (?,?,?,?,?,?,?,?,?)''',
        (obj["id"], obj["name"], obj["source"], obj["path"], obj.get("hash",""),
         obj.get("mtime",0), obj.get("kind","file"), obj.get("size",0), obj.get("updated_at",""))
    )
    db.commit()

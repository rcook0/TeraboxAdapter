import time
from core.db import get_db
from core.identity import new_global_id
from core.match import best_match

def link_objects():
    db = get_db()
    db.execute("DELETE FROM global_objects")
    db.execute("DELETE FROM mappings")
    rows = db.execute("SELECT * FROM objects").fetchall()
    groups = {}
    for row in rows:
        obj = dict(row)
        gid = None
        for existing_gid, members in groups.items():
            if best_match(obj, members):
                gid = existing_gid
                break
        if not gid:
            gid = new_global_id()
            groups[gid] = []
            db.execute("INSERT INTO global_objects VALUES (?,?,?)", (gid, obj["name"], time.time()))
        groups[gid].append(obj)
        db.execute("INSERT OR IGNORE INTO mappings VALUES (?,?,?)", (gid, obj["id"], obj["source"]))
    db.commit()
    return len(groups)

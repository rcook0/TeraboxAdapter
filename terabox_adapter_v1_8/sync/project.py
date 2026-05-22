from core.db import get_db

def load_projects():
    db = get_db()
    rows = db.execute('''
        SELECT g.global_id, g.canonical_name, o.*
        FROM global_objects g
        JOIN mappings m ON g.global_id = m.global_id
        JOIN objects o ON m.object_id = o.id
    ''').fetchall()
    projects = {}
    for row in rows:
        d = dict(row)
        gid = d["global_id"]
        projects.setdefault(gid, {"global_id": gid, "name": d["canonical_name"], "items": []})
        projects[gid]["items"].append(d)
    return projects

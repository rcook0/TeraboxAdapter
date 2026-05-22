import time
from core.db import get_db
from core.policy import choose_canonical
from sync.project import load_projects

def build_plan():
    db = get_db()
    db.execute("DELETE FROM decisions")
    plan = []
    for gid, project in load_projects().items():
        canonical = choose_canonical(project["items"])
        if not canonical:
            continue
        for item in project["items"]:
            if item["source"] == canonical["source"]:
                continue
            if item.get("hash") != canonical.get("hash"):
                step = {
                    "global_id": gid,
                    "name": project["name"],
                    "action": "sync",
                    "source": canonical["source"],
                    "target": item["source"],
                    "source_path": canonical["path"],
                    "target_path": item["path"],
                }
                plan.append(step)
                db.execute(
                    "INSERT INTO decisions (global_id,action,source,target,status,created_at) VALUES (?,?,?,?,?,?)",
                    (gid, "sync", canonical["source"], item["source"], "planned", time.time())
                )
    db.commit()
    return plan

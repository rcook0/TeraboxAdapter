import json
import time
from core.db import get_db
from core.logging import logger

def journal(action, details):
    db = get_db()
    db.execute("INSERT INTO journal (ts,action,details) VALUES (?,?,?)", (time.time(), action, json.dumps(details, sort_keys=True)))
    db.commit()

def execute_plan(plan, dry_run=True):
    results = []
    for step in plan:
        logger.info("plan step: %s -> %s [%s]", step["source"], step["target"], step["name"])
        if dry_run:
            results.append({"step": step, "status": "dry_run"})
            continue
        journal("execute_requested", step)
        results.append({"step": step, "status": "journaled"})
    return results

def rollback_last(limit=10):
    db = get_db()
    rows = db.execute("SELECT * FROM journal ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    for row in rows:
        logger.info("rollback candidate: %s %s", row["action"], row["details"])
    return [dict(r) for r in rows]

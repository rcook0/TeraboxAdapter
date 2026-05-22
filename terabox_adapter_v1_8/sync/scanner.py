import time
from core.db import get_db, upsert_object
from core.logging import logger
from sources import local, github, terabox, chatgpt

SCANNERS = {"local": local.scan, "github": github.scan, "terabox": terabox.scan, "chatgpt": chatgpt.scan}

def index_source(source):
    if source not in SCANNERS:
        raise ValueError(f"unknown source: {source}")
    logger.info("index source: %s", source)
    objs = SCANNERS[source]()
    for obj in objs:
        upsert_object(obj)
    db = get_db()
    db.execute("REPLACE INTO scan_state VALUES (?,?,?,?)", (source, time.time(), len(objs), "ok"))
    db.commit()
    return objs

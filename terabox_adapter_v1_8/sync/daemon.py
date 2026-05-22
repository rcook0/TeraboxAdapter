import time
from core.config import Config
from core.logging import logger
from sync.scanner import index_source
from sync.link import link_objects
from sync.conflicts import detect_conflicts
from sync.planner import build_plan
from sync.executor import execute_plan

def once(dry_run=True, sources=None):
    sources = sources or ["local", "github", "terabox", "chatgpt"]
    summary = {"indexed": {}, "groups": 0, "conflicts": [], "plan": [], "results": []}
    for source in sources:
        try:
            objs = index_source(source)
            summary["indexed"][source] = len(objs)
        except Exception as exc:
            logger.warning("source scan failed for %s: %s", source, exc)
            summary["indexed"][source] = f"error: {exc}"
    summary["groups"] = link_objects()
    summary["conflicts"] = detect_conflicts()
    summary["plan"] = build_plan()
    summary["results"] = execute_plan(summary["plan"], dry_run=dry_run)
    return summary

def loop(dry_run=True, interval=None):
    interval = interval or Config.DAEMON_INTERVAL
    logger.info("daemon started dry_run=%s interval=%ss", dry_run, interval)
    while True:
        summary = once(dry_run=dry_run)
        logger.info("cycle complete indexed=%s groups=%s conflicts=%s planned=%s",
                    summary["indexed"], summary["groups"], len(summary["conflicts"]), len(summary["plan"]))
        time.sleep(interval)

import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

class Config:
    DB_PATH = os.getenv("TB_DB", "/tmp/terabox_unified.db")
    ROOT = os.getenv("TB_ROOT", "./workspace_root")
    CACHE_DIR = os.getenv("TB_CACHE", "/tmp/terabox_cache")
    GH_TOKEN = os.getenv("TB_GH_TOKEN", "")
    META_TTL = int(os.getenv("TB_META_TTL", "30"))
    RETRY_MAX = int(os.getenv("TB_RETRY_MAX", "3"))
    RETRY_BASE_DELAY = float(os.getenv("TB_RETRY_BASE_DELAY", "0.5"))
    CACHE_MAX_MB = int(os.getenv("TB_CACHE_MAX_MB", "512"))
    WORKERS = int(os.getenv("TB_WORKERS", "4"))
    DAEMON_INTERVAL = int(os.getenv("TB_DAEMON_INTERVAL", "300"))
    POLICY = os.getenv("TB_POLICY", "local_first")

    @staticmethod
    def ensure_dirs():
        Path(Config.CACHE_DIR).mkdir(parents=True, exist_ok=True)
        Path(Config.ROOT).mkdir(parents=True, exist_ok=True)

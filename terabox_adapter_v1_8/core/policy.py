from core.config import Config

POLICIES = {
    "local_first": {"local": 100, "github": 80, "terabox": 60, "chatgpt": 50},
    "github_first": {"github": 100, "local": 80, "terabox": 60, "chatgpt": 50},
    "backup_first": {"terabox": 100, "github": 80, "local": 70, "chatgpt": 40},
}

def source_priority(source: str) -> int:
    return POLICIES.get(Config.POLICY, POLICIES["local_first"]).get(source, 0)

def choose_canonical(items):
    return sorted(items, key=lambda x: (source_priority(x["source"]), x.get("mtime", 0)), reverse=True)[0] if items else None

from core.auth import AuthManager
from core.api import TeraBoxAPI
from core.cache import LRUFileCache, MetadataCache
from core.config import Config
from core.identity import make_object_id

def scan():
    api = TeraBoxAPI(AuthManager(), LRUFileCache(), MetadataCache(Config.META_TTL))
    objects = []
    for item in api.list_files("/"):
        name = item["name"]
        objects.append({
            "id": make_object_id("terabox", name),
            "name": name,
            "source": "terabox",
            "path": "/" + name,
            "hash": item.get("hash", ""),
            "mtime": 0,
            "kind": "dir" if item.get("is_dir") else "file",
            "size": item.get("size", 0),
        })
    return objects

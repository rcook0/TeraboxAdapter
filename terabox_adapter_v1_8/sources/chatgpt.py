from core.identity import make_object_id
from core.hash import fingerprint_text

def scan_manifest(items=None):
    objects = []
    for item in items or []:
        name = item.get("name", "")
        payload = item.get("version", "") + item.get("path", "")
        objects.append({
            "id": make_object_id("chatgpt", name),
            "name": name,
            "source": "chatgpt",
            "path": item.get("path", ""),
            "hash": fingerprint_text(payload),
            "mtime": 0,
            "kind": item.get("kind", "workspace"),
            "size": item.get("size", 0),
        })
    return objects

def scan():
    return []

import os
from core.config import Config
from core.hash import hash_file
from core.identity import make_object_id, canonical_project_name

def scan(root=None):
    root = root or Config.ROOT
    objects = []
    if not os.path.exists(root):
        return objects

    for dirpath, dirnames, filenames in os.walk(root):
        if ".git" in dirnames:
            name = os.path.basename(dirpath)
            objects.append({
                "id": make_object_id("local", dirpath),
                "name": canonical_project_name(name),
                "source": "local",
                "path": dirpath,
                "hash": str(os.path.getmtime(dirpath)),
                "mtime": os.path.getmtime(dirpath),
                "kind": "repo",
                "size": 0,
            })
            dirnames.remove(".git")

        for filename in filenames:
            full = os.path.join(dirpath, filename)
            try:
                objects.append({
                    "id": make_object_id("local", full),
                    "name": filename,
                    "source": "local",
                    "path": full,
                    "hash": hash_file(full),
                    "mtime": os.path.getmtime(full),
                    "kind": "file",
                    "size": os.path.getsize(full),
                })
            except OSError:
                continue
    return objects

import os
import time
from collections import OrderedDict
from core.config import Config
from core.hash import fingerprint_text

class LRUFileCache:
    def __init__(self):
        Config.ensure_dirs()
        self.index = OrderedDict()
        self.total = 0
        self.max_bytes = Config.CACHE_MAX_MB * 1024 * 1024

    def path_for(self, key):
        return os.path.join(Config.CACHE_DIR, fingerprint_text(key))

    def get(self, key):
        if key not in self.index:
            return None
        path, size = self.index.pop(key)
        if not os.path.exists(path):
            return None
        self.index[key] = (path, size)
        return open(path, "rb")

    def set_bytes(self, key, data: bytes):
        path = self.path_for(key)
        with open(path, "wb") as f:
            f.write(data)
        self.index[key] = (path, len(data))
        self.total += len(data)
        self.evict()

    def evict(self):
        while self.total > self.max_bytes and self.index:
            _, (path, size) = self.index.popitem(last=False)
            try:
                os.remove(path)
            except FileNotFoundError:
                pass
            self.total -= size

class MetadataCache:
    def __init__(self, ttl):
        self.ttl = ttl
        self.store = {}

    def get(self, key):
        rec = self.store.get(key)
        if not rec:
            return None
        ts, value = rec
        return value if time.time() - ts <= self.ttl else None

    def set(self, key, value):
        self.store[key] = (time.time(), value)

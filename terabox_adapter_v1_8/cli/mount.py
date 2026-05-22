import sys
from fuse import FUSE
from core.auth import AuthManager
from core.api import TeraBoxAPI
from core.cache import LRUFileCache, MetadataCache
from core.config import Config
from fuse.filesystem import TeraBoxFS

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m cli.mount <mountpoint>")
        raise SystemExit(1)
    api = TeraBoxAPI(AuthManager(), LRUFileCache(), MetadataCache(Config.META_TTL))
    FUSE(TeraBoxFS(api), sys.argv[1], foreground=True, ro=True)

if __name__ == "__main__":
    main()

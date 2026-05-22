import stat
from fuse import Operations

class TeraBoxFS(Operations):
    def __init__(self, api):
        self.api = api

    def getattr(self, path, fh=None):
        st = self.api.stat(path)
        if st.get("is_dir"):
            return dict(st_mode=(stat.S_IFDIR | 0o755), st_nlink=2)
        return dict(st_mode=(stat.S_IFREG | 0o644), st_size=st.get("size", 0), st_nlink=1)

    def readdir(self, path, fh):
        return [".", ".."] + [f["name"] for f in self.api.list_files(path)]

    def read(self, path, size, offset, fh):
        return self.api.open_stream(path, offset, size).read(size)

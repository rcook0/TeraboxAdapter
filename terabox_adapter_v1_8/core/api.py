import io
from concurrent.futures import ThreadPoolExecutor
from core.config import Config
from core.logging import logger
from core.retry import with_retry

class TeraBoxAPI:
    def __init__(self, auth, file_cache, meta_cache):
        self.auth = auth
        self.file_cache = file_cache
        self.meta_cache = meta_cache
        self.pool = ThreadPoolExecutor(max_workers=Config.WORKERS)

    @with_retry
    def list_files(self, path):
        cached = self.meta_cache.get(path)
        if cached is not None:
            return cached
        logger.info("TeraBox LIST %s", path)
        data = [{"name": "example.txt", "size": 12, "is_dir": False, "hash": "mock"}]
        self.meta_cache.set(path, data)
        return data

    @with_retry
    def open_stream(self, path, offset=0, length=None):
        logger.info("TeraBox STREAM %s offset=%s length=%s", path, offset, length)
        data = b"Hello World\n"
        end = offset + length if length is not None else len(data)
        return io.BytesIO(data[offset:end])

    @with_retry
    def stat(self, path):
        if path == "/":
            return {"is_dir": True, "size": 0}
        name = path.strip("/").split("/")[-1]
        for item in self.list_files("/"):
            if item["name"] == name:
                return item
        raise FileNotFoundError(path)

    @with_retry
    def initiate_upload(self, path, size):
        logger.info("TeraBox INIT UPLOAD %s size=%s", path, size)
        return {"upload_id": "dummy", "chunk_size": 5 * 1024 * 1024}

    @with_retry
    def upload_chunk(self, upload_id, index, data):
        logger.info("TeraBox UPLOAD CHUNK %s index=%s size=%s", upload_id, index, len(data))
        return True

    @with_retry
    def finalize_upload(self, upload_id):
        logger.info("TeraBox FINALIZE %s", upload_id)
        return True

    def upload(self, path, fileobj):
        fileobj.seek(0, 2)
        size = fileobj.tell()
        fileobj.seek(0)
        meta = self.initiate_upload(path, size)
        futures, idx = [], 0
        while True:
            chunk = fileobj.read(meta["chunk_size"])
            if not chunk:
                break
            futures.append(self.pool.submit(self.upload_chunk, meta["upload_id"], idx, chunk))
            idx += 1
        for f in futures:
            f.result()
        return self.finalize_upload(meta["upload_id"])

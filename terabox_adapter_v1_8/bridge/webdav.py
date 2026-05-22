from flask import Flask, Response, abort
from core.auth import AuthManager
from core.api import TeraBoxAPI
from core.cache import LRUFileCache, MetadataCache
from core.config import Config

app = Flask(__name__)
api = TeraBoxAPI(AuthManager(), LRUFileCache(), MetadataCache(Config.META_TTL))

@app.route("/dav/", defaults={"req_path": ""})
@app.route("/dav/<path:req_path>")
def get_file(req_path):
    path = "/" + req_path
    try:
        st = api.stat(path)
    except FileNotFoundError:
        abort(404)
    if st.get("is_dir"):
        return Response("\n".join(i["name"] for i in api.list_files(path)), mimetype="text/plain")
    return Response(api.open_stream(path).read(), mimetype="application/octet-stream")

if __name__ == "__main__":
    app.run(port=8080)

import re
import uuid

def new_global_id() -> str:
    return str(uuid.uuid4())

def normalize_name(name: str) -> str:
    value = name.replace("\\", "/").strip("/").lower()
    value = re.sub(r"[^a-z0-9._/-]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value

def make_object_id(source: str, path_or_name: str) -> str:
    return f"{source}:{normalize_name(path_or_name)}"

def canonical_project_name(path_or_name: str) -> str:
    leaf = normalize_name(path_or_name).split("/")[-1]
    for suffix in [".git", ".zip", ".tar.gz"]:
        if leaf.endswith(suffix):
            leaf = leaf[:-len(suffix)]
    return leaf

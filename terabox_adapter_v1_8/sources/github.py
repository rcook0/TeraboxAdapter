import requests
from core.config import Config
from core.hash import fingerprint_text
from core.identity import make_object_id, canonical_project_name

def list_repos():
    if not Config.GH_TOKEN:
        return []
    headers = {"Authorization": f"Bearer {Config.GH_TOKEN}", "Accept": "application/vnd.github+json"}
    repos = []
    url = "https://api.github.com/user/repos?per_page=100&affiliation=owner,collaborator,organization_member"
    while url:
        r = requests.get(url, headers=headers, timeout=30)
        r.raise_for_status()
        repos.extend(r.json())
        url = None
        link = r.headers.get("Link", "")
        for part in link.split(","):
            if 'rel="next"' in part:
                url = part.split(";")[0].strip()[1:-1]
    return repos

def scan():
    objects = []
    for repo in list_repos():
        payload = "|".join([repo.get("full_name",""), repo.get("pushed_at","") or "", repo.get("default_branch","") or ""])
        objects.append({
            "id": make_object_id("github", repo["full_name"]),
            "name": canonical_project_name(repo["name"]),
            "source": "github",
            "path": repo["html_url"],
            "hash": fingerprint_text(payload),
            "mtime": 0,
            "kind": "repo",
            "size": repo.get("size", 0),
            "updated_at": repo.get("pushed_at", "") or repo.get("updated_at", ""),
        })
    return objects

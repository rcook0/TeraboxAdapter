from sync.project import load_projects

def detect_conflicts():
    conflicts = []
    for gid, project in load_projects().items():
        hashes = {i.get("hash") for i in project["items"] if i.get("hash")}
        if len(hashes) > 1:
            conflicts.append({
                "global_id": gid,
                "name": project["name"],
                "hashes": sorted(hashes),
                "sources": sorted({i["source"] for i in project["items"]}),
            })
    return conflicts

# TeraBox Adapter v1.8 — Autonomous Unified Storage Loop

Full roll-up through v1.8.

## Included layers
- TeraBox adapter core with auth/cache/retry/range-read/upload scaffolds
- Linux FUSE mount path
- Windows/WebDAV bridge path
- Local/GitHub/TeraBox/ChatGPT source registry
- Global identity graph
- Matching + conflict detection
- Policy-based canonical source selection
- Execution planning
- Dry-run/apply safety gate
- Rollback journal hooks
- Autonomous reconciliation daemon

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp config/example.env .env
```

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy config\example.env .env
```

## Main commands

```bash
python -m cli.tbx index local
python -m cli.tbx index github
python -m cli.tbx link
python -m cli.tbx conflicts
python -m cli.tbx plan
python -m cli.tbx apply --dry-run
python -m cli.tbx apply --confirm
python -m cli.tbx daemon --once --dry-run
python -m cli.tbx daemon --dry-run
```

## Linux mount

```bash
mkdir -p /mnt/terabox
python -m cli.mount /mnt/terabox
```

## Windows bridge

```bash
python -m bridge.webdav
net use Z: http://localhost:8080/dav
```

## Version roll-up

| Version | Theme |
|---|---|
| v1.1 | SQLite token persistence, cache, read-only FUSE |
| v1.2 | Streaming reads, metadata TTL cache, retry/backoff, WebDAV |
| v1.3 | HTTP range-ready reads, upload scaffold, LRU cache, concurrency |
| v1.4 | Sync engine, source registry, local/GitHub indexing |
| v1.5 | Global identity layer, mappings, matching, conflicts |
| v1.6 | Project abstraction, resolution, decision plans |
| v1.7 | Execution policies, dry-run/confirm, rollback journal |
| v1.8 | Autonomous reconciliation loop and incremental scan hooks |

## Current constraints
TeraBox API methods are still endpoint-stubbed until official credentials/endpoints are wired. GitHub destructive writes are intentionally disabled by default.

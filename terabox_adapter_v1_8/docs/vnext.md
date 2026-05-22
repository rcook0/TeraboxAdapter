# vNext Proposed — v1.9 Endpoint Reality + Source Manifests

## Semantic version rationale
v1.8 completes the control-plane skeleton. v1.9 should reduce abstraction risk by binding the system to real external surfaces and stable manifests.

## Scope
- TeraBox official API endpoint wiring behind feature flags
- GitHub repo manifest exporter/importer
- Android/Termux local manifest capture
- ChatGPT artifact manifest format
- Non-destructive reconciliation report

## Acceptance criteria
- `tbx daemon --once --dry-run` runs without network if GitHub token is absent
- Local source indexing works on desktop and Android/Termux
- GitHub source indexes all accessible repos when token is present
- Every object has stable `id`, `source`, `path`, `hash`, `kind`
- Plan generation never performs destructive writes unless `--confirm`

## Architectural direction
Keep source adapters dumb, keep identity/policy/planner central, and require all external systems to export a manifest shape compatible with `objects`.

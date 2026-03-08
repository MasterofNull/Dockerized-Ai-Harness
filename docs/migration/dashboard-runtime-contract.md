# Dashboard Runtime Contract

This slice declares the standalone operator dashboard for the portable harness.

## Scope

- localhost-only operator dashboard
- non-blocking UI service
- reads from the management API and health monitor only
- no legacy JSON snapshot collector or systemd-coupled dashboard server

## Current Runtime Model

- dashboard exposes `/` and `/api/overview`
- overview payload merges management status, management config, and health report data
- frontend is static and self-contained inside the service image

## Follow-on Work

- add control actions when the management API exposes start/stop/repair endpoints
- add richer panels for update, backup, restore, and audit surfaces
- wire dashboard smoke tests once container runtime is available here

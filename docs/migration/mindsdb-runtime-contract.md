# MindsDB Runtime Contract

This slice declares the standalone MindsDB integration for the portable harness.

## Scope

- pinned upstream MindsDB container image
- localhost-only API and GUI exposure
- host-directory persistence under the centralized stack root
- explicit dependencies on Postgres and Redis

## Current Runtime Model

- MindsDB is a declared integration service, not a vendored code import
- service is non-blocking and can fail independently without blocking the core stack
- health validation uses the local `/api/util/ping` endpoint once a container runtime is available

## Follow-on Work

- validate AIDB-to-MindsDB connectivity in a real runtime environment
- wire dashboard and management surfaces to report MindsDB readiness separately for API and GUI

# Core Services Slice

This slice declares the first portable runtime assets that do not depend on
service code migration from the source repository.

## Ready in This Slice

- PostgreSQL
- Redis
- Qdrant
- Embeddings

These are declared in:

- `compose/docker-compose.core.yaml`
- `compose/docker-compose.apps.yaml`
- `config/stack.env.example`
- `config/migration.yaml`

## Still Pending Migration

The following services remain in scope but are not yet self-contained in this
repo:

- llama_cpp
- hybrid_coordinator
- open_webui
- mindsdb
- dashboard
- health_monitor
- management_api

## Why This Slice Exists

It establishes a real portable runtime baseline and lets the control plane
bootstrap generated runtime assets into the centralized stack root without
pretending that the application services have already been migrated.

The embeddings service is the first extracted application-layer service. It
establishes the pattern for moving service code, shared config helpers, and
build contexts into this repo incrementally.

## Extraction States

- `ready_services`: extracted and accepted into the current standalone baseline
- `extracted_services_pending_validation`: vendored and declared locally, but
  not yet promoted to the ready baseline
- `pending_services`: not yet extracted into this repo

Current extracted-but-not-yet-ready service:

- `aidb`
- `hybrid_coordinator`

`aidb` means the repo now contains a sanitized imported AIDB service tree, but
the service has not yet been promoted to the ready baseline because runtime
validation and dependency integration still need to be completed.

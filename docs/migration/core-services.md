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

- embeddings
- llama_cpp
- aidb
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

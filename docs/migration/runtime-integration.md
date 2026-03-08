# Runtime Integration Slice

This slice adds repository-local runtime validation for the integrated backend
services without falsely promoting them to ready when the host lacks container
runtime prerequisites.

## Validation Entry Point

```bash
python3 scripts/validate_runtime_slice.py
```

## What It Validates

- core compose service declarations
- app compose service declarations
- Python syntax across:
  - `services/embeddings`
  - `services/aidb`
  - `services/hybrid-coordinator`
  - `services/shared`
- container runtime availability

## Promotion Rule

- if Docker is unavailable, promotion remains blocked
- if Docker becomes available, the next slice should add actual compose/runtime
  startup validation and only then promote extracted services to ready

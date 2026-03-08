# AIDB Extraction Contract

## Status

Planned and inventoried. Not yet vendored into this repository.

## Why This Exists

The current `aidb` service is the next major standalone migration target, but a
direct raw import of the upstream service tree is blocked by the repository's
secret guard due to legacy example syntax and credential-oriented identifiers in
the upstream files.

This contract records the exact import boundary so the next slice can sanitize
and extract the service deliberately rather than landing a noisy or policy-
violating copy.

## Source Location

`/home/hyperd/Documents/NixOS-Dev-Quick-Deploy/ai-stack/mcp-servers/aidb`

## Runtime Role

- FastAPI MCP/API service
- Depends on:
  - PostgreSQL
  - Redis
  - Qdrant
  - embeddings service
  - optional local LLM endpoint

## Expected Runtime Inputs

- Config file path
- Postgres connection parameters
- Redis connection parameters
- Qdrant connection parameters
- embeddings service URL
- local LLM URL
- secret-file based auth inputs
- telemetry output paths

## Known Import Challenges

- Secret-guard false positives on legacy docs and code patterns
- Large module surface including:
  - server
  - settings loader
  - middleware
  - RAG pipeline
  - discovery
  - telemetry
  - schema and DB integration
- Shared helper dependencies that need standalone-safe copies

## Next Required Work

1. Sanitize upstream example/doc patterns that trip the local secret guard.
2. Copy the AIDB service tree into a standalone-safe location in thin slices.
3. Add a standalone-specific Docker build contract.
4. Wire AIDB into `compose/docker-compose.apps.yaml`.
5. Add syntax and config validation first.
6. Add runtime validation after extraction lands cleanly.

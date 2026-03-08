# AIDB Extraction Contract

## Status

Sanitized import completed. Runtime validation still pending.

## Why This Exists

The current `aidb` service is the next major standalone migration target, but a
direct raw import of the upstream service tree is blocked by the repository's
secret guard due to legacy example syntax and credential-oriented identifiers in
the upstream files.

This contract records the import boundary and the sanitizing workflow used to
land the current repository-safe AIDB tree.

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

## Completed in Current Slice

1. Sanitized upstream import path created.
2. Repository-safe AIDB tree imported into `services/aidb`.
3. AIDB compose declaration restored in `compose/docker-compose.apps.yaml`.
4. Syntax-level validation added for the imported tree.

## Next Required Work

1. Validate the imported tree against required shared/runtime dependencies.
2. Add runtime validation for the AIDB container contract.
3. Promote AIDB from extracted pending validation to ready once verified.

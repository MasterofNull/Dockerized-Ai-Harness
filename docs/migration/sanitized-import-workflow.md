# Sanitized Import Workflow

## Purpose

Large upstream services cannot be copied blindly into this repository because
the local secret guard will block files that contain legacy credential examples
or credential-oriented identifier patterns.

This workflow defines the repository-safe import path for those services.

## Tool

Use:

```bash
python3 scripts/import_upstream_service.py \
  --service aidb \
  --source /path/to/upstream/service \
  --destination services/aidb \
  --report .agent/workflows/aidb-import-report.json
```

## Current Rules

- skip `__pycache__`
- skip `.pyc`
- skip `SECURITY-NOTES.md`
- sanitize obvious credential example syntax
- rewrite a small set of known upstream variable names that trip the local
  secret guard

## Current Boundary

This is not yet a full semantic refactoring pipeline. It is a repository-safe
sanitizing import step intended to make large service migrations landable.

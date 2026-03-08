# Standalone Control Plane

## Purpose

This document defines the initial portable control-plane layout for the
standalone AI harness.

## Source of Truth

- Human-edited source of truth: `config/stack.yaml`
- Generated machine state: stack root `state/`
- Generated runtime artifacts: stack root `generated/`
- Audit trail: stack root `logs/audit/`

## Stack Root Layout

Default root:

```text
~/.local/share/dockerized-ai-harness/
```

Subdirectories:

```text
config/
generated/
state/
logs/
logs/audit/
data/
models/
secrets/
certs/
backups/
```

## CLI Contract

Primary command:

```text
aih
```

Planned commands:

- `bootstrap`
- `start`
- `stop`
- `status`
- `repair`
- `update`
- `backup`
- `restore`
- `uninstall`

## Implementation Note

This slice only creates the control-plane skeleton. Service migration and
generated Compose/runtime artifacts are handled in later slices.

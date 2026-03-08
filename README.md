# Dockerized AI Harness

> Portable local AI infrastructure with a single declarative control plane, host-directory persistence, and a migration path away from NixOS-only service wiring.

<p align="center">
  <strong>Linux</strong> · <strong>macOS</strong> · <strong>Windows via WSL2</strong>
</p>

<p align="center">
  <code>Docker Compose</code>
  <code>Python Control CLI</code>
  <code>TLS-first</code>
  <code>GPU-preferred</code>
  <code>Host-directory persistence</code>
</p>

---

## What This Project Is

`Dockerized-AI-Harness` is the standalone, system-agnostic successor to the AI harness that originally lived inside the NixOS-first `NixOS-Dev-Quick-Deploy` repo.

The goal is not to build another toy compose bundle. The goal is to turn the existing AI stack into a portable, declarative operator system that can:

- bootstrap cleanly on supported hosts
- keep its data, config, certs, and state under one predictable stack root
- expose one management surface for users and AI agents
- fail gracefully with structured error reporting
- support bounded self-healing, updates, backup, restore, and uninstall workflows

This repository is the extraction target for that work.

## What It Does

The harness is being built as a full local AI operations layer, not just a single chat UI. It declares and manages:

- core infrastructure: `postgres`, `redis`, `qdrant`
- local AI runtime layers: `embeddings`, `llama.cpp`
- application services: `aidb`, `hybrid-coordinator`
- operator surfaces: `management-api`, `health-monitor`, `dashboard`
- end-user and analytics integrations: `open-webui`, `mindsdb`

The repo also carries the migration evidence, validation tooling, and control-plane code needed to move from the old systemd/NixOS world into a standalone deployment model.

## Design Priorities

This project is intentionally opinionated.

| Area | Decision |
| --- | --- |
| Deployment model | Declarative, Docker Compose centered |
| Control plane | Python CLI with machine-readable status surfaces |
| Persistence | Host directories under one centralized stack root |
| Security posture | Localhost-first, TLS-oriented, authenticated management surfaces |
| Runtime behavior | GPU-preferred with CPU-safe fallback |
| Failure behavior | Bounded retries, structured errors, graceful degradation |
| Updates | User-confirmed with rollback intent |
| Backup/restore | Built into the system design, not left as an afterthought |
| Portability target | Linux, macOS, Windows via WSL2 |
| Nix integration | Supported when detected, not required |

## Current Repository Status

The declaration phase is complete. The repository now contains portable contracts or extracted service trees for the full target stack.

### Ready portable services

- `postgres`
- `redis`
- `qdrant`
- `embeddings`

### Extracted and declared pending runtime promotion

- `mindsdb`
- `open_webui`
- `dashboard`
- `health_monitor`
- `management_api`
- `llama_cpp`
- `aidb`
- `hybrid_coordinator`

### Current hard gate

Real runtime promotion is blocked in the current environment because no supported container runtime is installed here:

- `docker`: not available
- `podman`: not available
- `nerdctl`: not available

That means the repo can be validated structurally and syntactically right now, but actual container startup and health promotion must happen on a machine with a working container runtime.

## Repo Layout

| Path | Purpose |
| --- | --- |
| `config/` | Declarative contracts for the stack and service integrations |
| `compose/` | Runtime compose layers for infrastructure and app services |
| `src/aih/` | Python control plane for bootstrap, status, and future management workflows |
| `services/` | Extracted or declared service runtime assets |
| `tests/` | Contract, compose, bootstrap, and runtime-validation tests |
| `docs/migration/` | Service-by-service migration contracts and notes |
| `.agent/` | Workflow evidence, decisions, and migration artifacts |

## How To Use It

### 1. Inspect the control plane

```bash
./scripts/aih --help
./scripts/aih --format json status
```

### 2. Validate the repo state

```bash
python3 -m unittest discover -s tests
python3 scripts/validate_runtime_slice.py
```

### 3. Materialize generated stack assets

```bash
./scripts/aih --format json bootstrap
```

That writes generated runtime artifacts into the stack root, by default:

```bash
~/.local/share/dockerized-ai-harness
```

### 4. Review the generated layout

The generated stack root is designed to centralize:

- `generated/compose`
- `generated/config`
- `generated/env`
- `state`
- `logs`
- `data`
- `models`
- `secrets`
- `certs`
- `backups`

## New User Guidance

If you are new to this repo, start here:

1. Read [`config/stack.yaml`](config/stack.yaml).
2. Read [`docs/architecture/standalone-control-plane.md`](docs/architecture/standalone-control-plane.md).
3. Run `./scripts/aih --format json status`.
4. Run the test suite.
5. Review the migration contracts under [`docs/migration/`](docs/migration/runtime-integration.md).

## AI Agent Guidance

If you are an agent working in this repository:

- treat `config/stack.yaml` and generated config contracts as the runtime source of truth
- preserve host-directory persistence and localhost-first defaults
- do not regress bounded remediation behavior into infinite retry loops
- prefer declarative service additions over ad hoc helper scripts
- preserve machine-readable outputs and structured validation artifacts
- do not bypass secret scanning or weaken auth defaults to “make things work”

## Verification Commands

These are the current baseline verification commands for the repo:

```bash
python3 -m unittest discover -s tests
python3 scripts/validate_runtime_slice.py
./scripts/aih --format json bootstrap
./scripts/aih --format json status
git status --short
```

## Migration Notes

This repo preserves the migration trail instead of pretending it appeared fully formed.

- Original bootstrap README content is preserved in [`docs/archive/original-project-init-readme.md`](docs/archive/original-project-init-readme.md).
- The upstream source repo remains `/home/hyperd/Documents/NixOS-Dev-Quick-Deploy`.
- Large upstream service trees were imported with `scripts/import_upstream_service.py`.
- Runtime validation evidence is tracked in `.agent/workflows/`.

## Funding

If this project is useful to you, you can support the work here:

- `GitHub Sponsors:` [github.com/sponsors/MasterofNull](https://github.com/sponsors/MasterofNull)
- `Ko-fi:` [ko-fi.com/MasterofNull](https://ko-fi.com/MasterofNull)
- `Project support and donations:` [Hyper-NixOS Support / Donations](https://github.com/MasterofNull/Hyper-NixOS#-support--donations)

The same funding surface is mirrored in [`.github/FUNDING.yml`](.github/FUNDING.yml).

## Project Tone

This harness is meant to look and behave like operator infrastructure:

- explicit instead of magical
- portable instead of host-bound
- auditable instead of opaque
- agent-friendly without becoming agent-dependent

---

Built as a standalone deployment surface for a full local AI stack, not just a compose demo.

# Dockerized AI Harness

```text
    ____             __             _              __   ___    ____
   / __ \____  _____/ /_____  _____(_)___  ___  __/ /  /   |  /  _/
  / / / / __ \/ ___/ //_/ _ \/ ___/ /_  / / _ \/ / /  / /| |  / /
 / /_/ / /_/ / /__/ ,< /  __/ /  / / / /_/  __/ / /  / ___ |_/ /
/_____/\____/\___/_/|_|\___/_/  /_/ /___/\___/_/_/  /_/  |_/___/

  Harness-grade local AI infrastructure for operators, builders, and agents.
```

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

<p align="center">
  <img alt="Platform Linux macOS WSL2" src="https://img.shields.io/badge/Platforms-Linux%20%7C%20macOS%20%7C%20WSL2-3b82f6?style=flat-square" />
  <img alt="Runtime Docker Compose" src="https://img.shields.io/badge/Runtime-Docker%20Compose-0ea5e9?style=flat-square" />
  <img alt="Control Plane Python CLI" src="https://img.shields.io/badge/Control%20Plane-Python%20CLI-10b981?style=flat-square" />
  <img alt="Security TLS First" src="https://img.shields.io/badge/Security-TLS%20First-f59e0b?style=flat-square" />
  <img alt="Acceleration GPU Preferred" src="https://img.shields.io/badge/Acceleration-GPU%20Preferred-ef4444?style=flat-square" />
</p>

<p align="center">
  <a href="https://github.com/sponsors/MasterofNull"><strong>Sponsor on GitHub</strong></a>
  ·
  <a href="https://ko-fi.com/MasterofNull"><strong>Support on Ko-fi</strong></a>
  ·
  <a href="https://github.com/MasterofNull/Hyper-NixOS#-support--donations"><strong>Funding / Donations</strong></a>
</p>

<p align="center">
  <a href="https://github.com/sponsors/MasterofNull">
    <img alt="GitHub Sponsors" src="https://img.shields.io/badge/GitHub%20Sponsors-MasterofNull-181717?style=for-the-badge&logo=github" />
  </a>
  <a href="https://ko-fi.com/MasterofNull">
    <img alt="Ko-fi" src="https://img.shields.io/badge/Ko--fi-MasterofNull-ff5f5f?style=for-the-badge&logo=ko-fi&logoColor=white" />
  </a>
  <a href="https://github.com/MasterofNull/Hyper-NixOS#-support--donations">
    <img alt="Support the Project" src="https://img.shields.io/badge/Support-Indie%20Development-bc9a5f?style=for-the-badge" />
  </a>
</p>

---

<p align="center">
  <strong>Quick Nav</strong><br />
  <a href="#what-this-project-is">Overview</a> ·
  <a href="#what-makes-the-harness-notable">Why It Matters</a> ·
  <a href="#major-harness-capabilities">Capabilities</a> ·
  <a href="#design-priorities">Design</a> ·
  <a href="#current-repository-status">Status</a> ·
  <a href="#how-to-use-it">Usage</a> ·
  <a href="#support-the-project">Support</a>
</p>

## What This Project Is

`Dockerized-AI-Harness` is the standalone, system-agnostic successor to the AI harness that originally lived inside the NixOS-first `NixOS-Dev-Quick-Deploy` repo.

The goal is not to build another toy compose bundle. The goal is to turn the existing AI stack into a portable, declarative operator system that can:

- bootstrap cleanly on supported hosts
- keep its data, config, certs, and state under one predictable stack root
- expose one management surface for users and AI agents
- fail gracefully with structured error reporting
- support bounded self-healing, updates, backup, restore, and uninstall workflows

This repository is the extraction target for that work.

## At A Glance

| Signal | Value |
| --- | --- |
| Audience | Operators, builders, power users, and AI agents |
| Primary interface | `./scripts/aih` Python management CLI |
| Runtime model | Declarative Compose layers plus generated config contracts |
| Persistence model | Centralized host-directory stack root |
| Security model | Localhost-first, TLS-oriented, authenticated control surfaces |
| Current maturity | Structurally migrated, pending full runtime promotion |
| Current hard gate | Container runtime validation is not available in this environment |

## Identity

This is an infrastructure repo, but it is not trying to be anonymous infrastructure.

- operator-first instead of demo-first
- agent-compatible instead of agent-dependent
- portable without erasing the advanced workflow features that made the original harness worth extracting
- built with an indie systems mindset: practical, opinionated, sharp-edged where necessary, and deliberately high-leverage

## What It Does

The harness is being built as a full local AI operations layer, not just a single chat UI. It declares and manages:

- core infrastructure: `postgres`, `redis`, `qdrant`
- local AI runtime layers: `embeddings`, `llama.cpp`
- application services: `aidb`, `hybrid-coordinator`
- operator surfaces: `management-api`, `health-monitor`, `dashboard`
- end-user and analytics integrations: `open-webui`, `mindsdb`

The repo also carries the migration evidence, validation tooling, and control-plane code needed to move from the old systemd/NixOS world into a standalone deployment model.

## What Makes The Harness Notable

This project is notable because the deployment layer is only one part of the system. The harness is also meant to preserve the higher-order AI workflow features that made the original stack interesting in the first place.

### Tooling Layer

The harness is designed to expose a structured tooling layer to both humans and AI agents rather than forcing everything through one opaque chat endpoint.

- declarative service registry and generated runtime contracts
- tool discovery surfaces in AIDB
- management and health APIs intended for both operators and agents
- dashboard and UI surfaces that sit on top of those same machine-readable APIs
- migration path for custom harness-layer tooling, workflows, and commands

### Progressive Disclosure

The original system was built around progressive disclosure instead of always dumping the entire capability surface into every interaction. That model remains part of the standalone target.

- minimal-to-detailed capability exposure depending on task context
- token-discipline for remote and local orchestration loops
- explicit discovery paths for tools, docs, and runtime state
- design intent to make the stack usable by agents without wasting context budget

### Recursive Improvement Loops

The harness is also intended to preserve the recursive and feedback-oriented workflow model from the source system.

- iterative local improvement loops instead of one-shot responses
- bounded self-healing and retry policies
- feedback collection paths that can be used to refine routing and behavior
- architecture support for pessimistic, one-change-per-cycle improvement workflows

### Continuous Learning and Pattern Retention

The extracted app services already reflect that this is not just a static inference bundle.

- continuous learning daemons and learning-data paths in the hybrid coordinator layer
- interaction tracking and telemetry pathways
- pattern extraction, fine-tuning data paths, and memory-oriented service design
- RAG-oriented retrieval surfaces backed by embeddings, Qdrant, and AIDB

### Agent-Facing System Design

The harness is being shaped as an operator system that AI agents can actually work with.

- machine-readable status and runtime evidence
- contract-first migration slices
- centralized stack root for predictable inspection and repair
- explicit auditability and eventual backup / restore / update workflows
- service graph designed for both direct user operation and agent mediation

## Major Harness Capabilities

Once fully runtime-validated on a machine with a container engine, the target system is meant to provide:

- local retrieval-augmented workflows through embeddings, Qdrant, and AIDB
- recursive language-model style multi-turn augmentation through the hybrid coordinator layer
- progressive disclosure for capability, documentation, and tool surfacing
- semantic tooling and discovery-oriented execution paths
- continuous learning and feedback-driven refinement
- self-healing health supervision with bounded remediation
- management, dashboard, and UI layers on top of the same local control-plane APIs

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

## Design Considerations

The harness is intentionally trying to preserve advanced behavior without recreating the exact host-bound architecture of the old repo.

- The standalone version keeps the agentic and recursive workflow goals, but moves them behind portable runtime contracts.
- It keeps progressive disclosure, continuous learning, and tool discovery in scope instead of stripping the project down to “just containers”.
- It prefers machine-readable local APIs and generated contracts over host-specific systemd wiring.
- It preserves non-blocking operator surfaces like the dashboard and Open WebUI while keeping the core stack authoritative.
- It treats runtime validation as a real gate. A service is not considered fully promoted just because its compose block exists.

## Current Repository Status

The declaration phase is complete. The repository now contains portable contracts or extracted service trees for the full target stack.

> [!IMPORTANT]
> Structural migration is in place. Runtime promotion is still gated on validating the stack on a machine with a working container runtime.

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

## Support The Project

If this harness is useful to you, support helps fund the deeper work: cross-platform runtime validation, self-healing workflows, backup and restore automation, agent tooling, and the rest of the standalone migration effort.

<p align="center">
  <a href="https://github.com/sponsors/MasterofNull">
    <img alt="Sponsor on GitHub" src="https://img.shields.io/badge/Sponsor%20on-GitHub-181717?style=for-the-badge&logo=github" />
  </a>
  <a href="https://ko-fi.com/MasterofNull">
    <img alt="Support on Ko-fi" src="https://img.shields.io/badge/Support%20on-Ko--fi-ff5f5f?style=for-the-badge&logo=ko-fi&logoColor=white" />
  </a>
  <a href="https://github.com/MasterofNull/Hyper-NixOS#-support--donations">
    <img alt="Funding and Donations" src="https://img.shields.io/badge/Funding%20%26%20Donations-Indie%20Infra-bc9a5f?style=for-the-badge" />
  </a>
</p>

## New User Guidance

If you are new to this repo, start here:

1. Read [`config/stack.yaml`](config/stack.yaml).
2. Read [`docs/architecture/standalone-control-plane.md`](docs/architecture/standalone-control-plane.md).
3. Run `./scripts/aih --format json status`.
4. Run the test suite.
5. Review the migration contracts under [`docs/migration/`](docs/migration/runtime-integration.md).

> [!TIP]
> Treat this repository as an operator system, not a single-app project. Start with the control plane and contracts first, then move outward into the individual services.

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

<p align="center">
  <strong>Built as a standalone deployment surface for a full local AI stack, not just a compose demo.</strong>
</p>

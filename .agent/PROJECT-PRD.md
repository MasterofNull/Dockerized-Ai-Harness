# Product Requirements Document: Dockerized-Ai-Harness

## 1. Executive Summary
- Goal: convert the current AI stack harness into a standalone, system-agnostic deployment that can be quickly deployed on Linux, macOS, or Windows hosts with Docker support
- Owner: hyperd
- Source system: `/home/hyperd/Documents/NixOS-Dev-Quick-Deploy`
- Problem: the current AI stack is coupled to NixOS modules, systemd units, and repo-local assumptions that make fast reuse on arbitrary systems difficult
- MVP outcome: a portable repository that can bring up the core AI stack with `docker compose up`, document required host prerequisites, and provide repeatable verify and rollback commands

## 2. Scope
- In scope:
  - [ ] Inventory the AI stack components currently living in `NixOS-Dev-Quick-Deploy`
  - [ ] Separate host-specific concerns from portable containerized services
  - [ ] Define a Docker Compose deployment baseline for the portable stack
  - [ ] Establish environment variable, volume, and network contracts
  - [ ] Add bootstrap, smoke test, and teardown workflows
  - [ ] Document migration phases from NixOS-bound harness to standalone harness
- Out of scope:
  - [ ] Reproducing every NixOS desktop/workstation feature
  - [ ] Replacing all host-level provisioning on day one
  - [ ] GPU auto-tuning across every vendor in MVP
  - [ ] Optional dashboards and ancillary tooling until the core services are portable

## 3. Primary User Journeys
1. Clone this repo on any Docker-capable host and bring up the baseline AI harness quickly.
2. Configure local overrides with environment files instead of editing source.
3. Verify service health with a single smoke-check command.
4. Shut the stack down and remove volumes cleanly when rollback is needed.
5. Incrementally port additional services from the source NixOS repo without destabilizing the portable baseline.

## 4. Tech Stack
- Preferred stack: docker-compose+python+shell+optional-local-model-runtime
- Minimum host requirements:
  - Docker Engine or compatible Compose runtime
  - Git
  - POSIX shell for helper scripts
- Deployment targets:
  - Linux with Docker
  - macOS with Docker Desktop or compatible runtime
  - Windows via WSL2 + Docker Desktop or compatible runtime
- Configuration model:
  - `.env` and `.env.local` style overrides
  - bind mounts or named volumes for persistent state
  - no NixOS-only configuration required for MVP

## 5. Architecture
- Portable core services:
  - API/orchestration services that can run as containers
  - stateful backing services such as PostgreSQL, Redis, and Qdrant when needed
  - optional local model runtime behind an explicit profile or compose override
- Non-portable concerns to isolate:
  - systemd service wiring
  - NixOS module definitions
  - machine-specific paths, users, and hardware toggles
- Integration notes:
  - preserve clear boundaries between app config, secrets, and persistent data
  - default all inter-service networking to internal Docker networks
  - keep external port exposure minimal and explicit

## 6. Security + Config
- Secret handling:
  - [ ] No hardcoded secrets, tokens, or credentials
  - [ ] Environment-file or secret-provider based injection only
  - [ ] Safe development defaults that do not expose services beyond localhost unless requested
- Safety:
  - [ ] `up`, `verify`, and `down` commands documented for every delivered slice
  - [ ] Validation evidence captured per slice
  - [ ] Data directories and named volumes clearly identified before destructive operations

## 7. Implementation Phases
1. Phase 01 Foundation
   - inventory source AI stack, choose MVP service set, define portability rules
2. Phase 02 Portable Baseline
   - add the standalone declarative control plane, config model, CLI skeleton,
     and stack-root contract
3. Phase 03 Service Migration
   - port services from the NixOS repo in thin validated slices
4. Phase 04 Hardening + Handoff
   - add rollback docs, ops runbook, and host-specific notes

## 9. Decision Contract

- Full feature parity is the target state.
- Runtime source of truth must be portable and declarative.
- Python CLI is the primary management interface.
- Stack root is centralized, per-user, and host-directory based.
- TLS, authenticated management, structured errors, self-healing, updates,
  backup/restore, and uninstall are first-release requirements.
- Default deployment is localhost-only and Nix/NixOS-independent unless such
  environments are detected.

## 8. Success Criteria
- [ ] A new machine can start the MVP stack with documented prerequisites only
- [ ] The core service graph is defined in repository-controlled compose/config files
- [ ] Smoke validation passes after bootstrap
- [ ] Rollback path (`docker compose down` plus optional volume cleanup) is documented and tested
- [ ] Remaining NixOS-only dependencies are explicitly tracked instead of being hidden assumptions

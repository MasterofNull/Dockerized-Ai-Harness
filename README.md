# Dockerized AI Harness

This repository was bootstrapped with `scripts/ai/aqd workflows project-init` to become the standalone, system-agnostic successor to the AI stack currently embedded in `/home/hyperd/Documents/NixOS-Dev-Quick-Deploy`.

## Current Goal

Extract the portable parts of the existing AI stack from the NixOS-first repository and rebuild them here behind a Docker-first deployment path that can be used on any Docker-capable system.

## What `project-init` Created

- `.agent/` for PRD, rules, workflow evidence, and startup helpers
- `.claude/` for compact command-oriented project context
- `.agents/plans/` for phase and slice planning
- `.vscode/tasks.json` for local workflow shortcuts
- `.git/hooks/pre-commit` and `.git/hooks/pre-push` for secret scanning

## Recommended Run Order

1. Review the project contract in `.agent/PROJECT-PRD.md`.
2. Review the approved architecture in `.agent/workflows/decision-contract-2026-03-08.md`.
3. Review the control-plane plan in `.agents/plans/phase-02-control-plane.md`.
4. Use `config/stack.yaml` as the initial standalone source of truth.
5. Build migration slices against the Python control plane under `src/`.
6. Inventory and port source services from `/home/hyperd/Documents/NixOS-Dev-Quick-Deploy` in validated slices.
7. Use `compose/docker-compose.core.yaml` as the first portable runtime asset slice.
8. Use `compose/docker-compose.apps.yaml` for migrated application services.
9. Use `scripts/import_upstream_service.py` for sanitized large-service imports.
10. Use `scripts/validate_runtime_slice.py` for backend runtime integration validation.

## Immediate Next Commands

```bash
git status --short
sed -n '1,220p' .agent/PROJECT-PRD.md
sed -n '1,260p' .agent/workflows/decision-contract-2026-03-08.md
./scripts/aih --help
python3 -m unittest discover -s tests
```

If you want to drive the guided API-assisted workflow later, set `HYBRID_URL` and run:

```bash
.agent/commands/start-workflow.sh "plan the first portable deployment slice"
```

## Source of Truth for Migration

Until standalone assets are added here, the implementation source of truth remains the upstream stack in:

`/home/hyperd/Documents/NixOS-Dev-Quick-Deploy`

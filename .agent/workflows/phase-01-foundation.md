# Phase 01 Foundation

## Objective
Create the migration baseline for a portable AI harness before any service porting begins.

## Scope Lock
- Problem statement:
  - convert the current AI stack harness into a standalone system-agnostic deployment that can be quickly deployed on any system
- Constraints:
  - docker-compose+python+shell+optional-local-model-runtime
- Out of scope:
  - Full parity with NixOS workstation provisioning
  - UI polish and optional integrations before the deploy path is stable

## Task Slices
1. Inventory the source AI stack in `NixOS-Dev-Quick-Deploy` and classify components as portable, host-bound, or deferred.
2. Define the MVP standalone deployment boundary and required backing services.
3. Add repository structure for portable deployment assets:
   - compose files
   - env templates
   - bootstrap scripts
   - smoke/health scripts
4. Document deploy, verify, and rollback commands for the first thin slice.
5. Capture known migration blockers and unresolved NixOS-specific dependencies.

## Validation
- Documentation validation:
  - PRD and phase plan reflect the standalone deployment goal
- Repository validation:
  - generated AI layer is present and internally coherent
- Future implementation gate:
  - no service migration begins until MVP boundary and host prerequisites are written down

## Evidence
- Files changed:
  - `.agent/PROJECT-PRD.md`
  - `.agent/workflows/phase-01-foundation.md`
  - `README.md`
- Commands run:
  - `scripts/ai/aqd workflows project-init --target /home/hyperd/Documents/Dockerized-Ai-Harness ...`
- Test output:
  - project scaffold created successfully
- Rollback command:
  - `rm -rf /home/hyperd/Documents/Dockerized-Ai-Harness/{.agent,.agents,.claude,.vscode,.git}`

# Phase 02 Control Plane

## Objective

Create the standalone declarative control-plane skeleton that all migrated
services will attach to.

## Scope Lock

- Build the central source-of-truth layout before porting the full stack.
- Do not attempt full service migration in the same slice.
- Keep the repo self-contained and cross-platform aware.

## Deliverables

1. Project layout for config, generated artifacts, and management code.
2. Python CLI skeleton for:
   - bootstrap
   - start
   - stop
   - status
   - repair
   - update
   - backup
   - restore
   - uninstall
3. Default YAML config schema seed.
4. Documented centralized stack-root layout.
5. Structured state and audit file locations.

## Validation

- CLI entrypoint prints help successfully.
- Config seed is readable and structurally coherent.
- Repository layout matches the approved decision contract.

## Rollback

- Remove newly added control-plane files and directories.

# Management API Runtime Contract

This slice declares the first standalone management API service for the harness.

## Scope

- localhost-first management API service in `services/management-api`
- required authentication from host-managed secret material
- optional TLS activation when shared bootstrap cert files are present
- read-only visibility into bootstrap state, generated assets, and migration status

## Endpoints

- `/health`
  - unauthenticated service health for container orchestration
- `/v1/status`
  - authenticated status payload for users and agents
- `/v1/config`
  - authenticated view of stack and profile declarations

## Current Validation Boundary

- compose declaration exists
- service source compiles
- auth contract is declared
- runtime promotion remains blocked until container execution is available in this environment

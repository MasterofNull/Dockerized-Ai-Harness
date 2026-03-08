# Standalone Deployment Decision Contract

Date: 2026-03-08
Status: Approved
Owner: <repo-owner>

## Purpose

This document records the approved architecture and product boundary for the
standalone AI stack harness. It is the implementation contract for Phase 02 and
later migration slices.

## Approved Decisions

### Product Boundary

- The standalone repo targets full feature parity with the current AI stack
  harness rather than a reduced MVP.
- All stack services and harness-layer tooling are in scope.
- The new repo must be fully self-contained rather than depending on the source
  NixOS repository at runtime.
- Cleanup and refactor discipline is preferred over fast parity through broad
  mirroring.

### Runtime Model

- The current harness is understood to be primarily NixOS declarative and
  systemd-managed.
- The target harness must use a portable declarative runtime source of truth
  independent of NixOS.
- The runtime control plane will be driven from a central YAML configuration
  model plus generated artifacts.
- Helper scripts may exist, but they must not become a second control plane.

### Platform Support

- Required host platforms:
  - Linux
  - macOS
  - Windows via WSL2
- Required container architectures:
  - amd64
  - arm64
- Intel-class hosts map to amd64.
- Apple Silicon maps to arm64.

### Service Model

- All system features are enabled by default.
- GPU acceleration is preferred by default.
- The system must fall back safely to CPU mode with clear notice when GPU
  support is unavailable or unsuitable.
- `nixos-docs` is excluded from the default stack because the standalone harness
  must be generally system-agnostic.
- Nix and NixOS integration should activate only when such environments are
  detected.

### Security and Networking

- TLS is enabled by default.
- Bootstrap must help new users generate and manage secrets, credentials, and
  certificates.
- Networking defaults to localhost-only exposure unless the user explicitly opts
  into broader reachability.
- The management API must be localhost-only by default and authenticated by
  default.
- The management API should use the same TLS trust model as the rest of the
  stack.
- The user provides one master secret during bootstrap.
- The system derives per-service secrets internally from that master secret.

### Data and State

- Persistence uses explicit host directories by default.
- The stack uses one centralized per-user stack root under the user home
  directory.
- The centralized root must contain organized areas for data, configs, certs,
  secrets, logs, models, and state.
- Backup and restore automation is required in the first release.
- Backup of secrets and TLS private material requires explicit confirmation.
- Cross-machine restore is required, with host-specific settings revalidated.
- Uninstall is required in the first release.
- Uninstall defaults to full wipe, but only after explicit confirmation.

### Control Plane

- A single top-level management CLI is the required primary user interface.
- The CLI owns bootstrap, start, stop, status, repair, update, backup, restore,
  and uninstall workflows.
- The primary implementation language is Python.
- Shell may be used only as a thin internal helper where unavoidable.
- YAML is the human-edited declarative source of truth.
- JSON is used for generated state, status, reports, and machine-readable
  outputs.
- A host Python installation is required as a prerequisite.
- Bootstrap must create and manage the harness's own local virtual environment.

### Prerequisites and Detection

- Docker and Compose are required managed prerequisites.
- Git is a required managed prerequisite.
- The CLI should detect missing prerequisites and attempt limited safe
  remediation where practical.
- If remediation is not practical, the CLI must stop with structured errors and
  targeted guidance.
- `curl` and shell utilities should not be user-facing hard requirements if the
  Python CLI can perform the work directly.

### Bootstrap and Operation

- Bootstrap must support both interactive and non-interactive modes.
- Bootstrap must support both connected and offline-aware workflows.
- Full offline bundle generation is not a first-release blocker.
- Bootstrap must detect system capabilities, recommend model/runtime choices,
  and allow user overrides.
- Model downloads are driven by machine capability plus explicit user choice.
- Unsupported features should fail gracefully.
- The system should try to identify and remediate root failures automatically
  where possible, then fail with clear structured notices if recovery is not
  possible.

### Self-Healing and Reliability

- Self-healing is enabled by default.
- Self-healing and remediation flows must use bounded retries, cooldowns, and
  structured error codes.
- The system must not enter unbounded remediation loops.
- Every service must participate in a formal health and readiness contract.
- Structured machine-readable error reporting is required across bootstrap,
  runtime, repair, backup, restore, update, and uninstall workflows.

### Updates, Rollback, and Snapshots

- Updates are required in the first release.
- Update execution requires user-in-the-loop confirmation.
- Automatic updates cover containers, config artifacts, and service code.
- Model updates are separate and user-confirmed.
- Knowledge/data refresh is separate and user-confirmed.
- Failed updates must automatically roll back.
- The system must record a known-good deployment snapshot before every update,
  backup, restore, and remediation action.
- Lightweight deployment snapshots are always required.
- Full mutable data snapshots are required only for higher-risk operations.

### Observability and Audit

- Health endpoints, logs, CLI diagnostics, and the dashboard are all in scope.
- Dashboard failure must not block core stack success.
- The management plane must expose a local machine-readable API in addition to
  the CLI.
- Audit logging is required for management actions.
- Audit logs should be append-only at the application level with retention and
  rotation controls.

### Supply Chain and Extensibility

- First release should include pragmatic license and third-party asset
  validation.
- The architecture should remain extension-friendly internally.
- A formal user-facing extension/plugin model is deferred until after parity is
  established.

## Immediate Implementation Rule

Phase 02 must create the portable control-plane skeleton first. Service
migration should then proceed in thin validated slices against that skeleton.

# Health Monitor Runtime Contract

This slice declares the standalone health monitor for the portable harness.

## Scope

- localhost-first authenticated health monitor service
- probe registry for migrated core services
- management API integration for stack status visibility
- bounded remediation state with retry and cooldown policy

## Current Runtime Model

- no privileged socket or direct container-engine access
- direct HTTP and TCP probes for declared services
- remediation output is structured and bounded
- escalation uses stable error codes instead of endless retries

## Follow-on Work

- attach repair commands to the management API once start/stop/repair actions are implemented
- extend probe coverage to `open_webui`, `mindsdb`, and `dashboard` once those slices land
- persist audit records for remediation actions into the centralized audit log path

# Open WebUI Runtime Contract

This slice declares the standalone Open WebUI integration for the portable harness.

## Scope

- pinned upstream Open WebUI container image
- localhost-only bind
- mounted host-directory persistence
- wired to the standalone `llama.cpp` OpenAI-compatible endpoint

## Current Runtime Model

- Open WebUI is a declared integration service, not a vendored code import
- authentication is disabled by default in this slice and should be revisited during secrets/bootstrap hardening
- service is non-blocking and can fail independently without blocking the core stack

## Follow-on Work

- attach bootstrap-driven admin credential setup
- route dashboard links into the Open WebUI endpoint
- validate first-run persistence and auth bootstrap once container runtime is available

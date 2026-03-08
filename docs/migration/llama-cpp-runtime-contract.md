# llama.cpp Runtime Contract

This slice declares the standalone local-LLM runtime for the portable harness.

## Scope

- local build wrapper for the official `ghcr.io/ggml-org/llama.cpp:server` image family
- deterministic model/runtime contract in `config/llama-cpp.yaml`
- default service declaration in `compose/docker-compose.apps.yaml`
- GPU-first startup with bounded CPU-safe fallback notice

## Current Validation Boundary

- compose declaration exists in the standalone repo
- local wrapper image is buildable once Docker is available
- runtime entrypoint records whether GPU mode or CPU fallback was selected
- promotion to `ready_services` remains blocked until container runtime validation is available in this environment

## Follow-on Work

- bootstrap-driven hardware detection should map host capabilities onto `config/llama-cpp.yaml`
- model acquisition, checksum verification, and offline bundle support should attach to this contract instead of ad hoc service env vars
- management API and health monitor should consume the runtime notice file and expose the active inference mode

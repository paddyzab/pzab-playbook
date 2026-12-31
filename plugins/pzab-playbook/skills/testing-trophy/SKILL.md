---
name: testing-trophy
description: Design, run, or bootstrap a 4-layer Testing Trophy (Unit + Contract, Headless Integration Flows, Mock UI Wiring UAT, Real-Backend Browser/App UAT). Use when designing a test strategy, isolating platform-specific tests, adding automated UI UAT with screenshots, or verifying changes before commit/release.
---

# 4-Layer Testing Trophy

Structures verification so bugs fail at the fastest deterministic layer while real UI/backend integration stays guarded.

## The 4 Layers

| Layer | Scope | Backend / I/O | Cadence |
| :--- | :--- | :--- | :--- |
| **0. Static & Privacy** | Lint/vet, race detector, cross-compile check, secret scan | Offline | Every commit |
| **1. Unit & Contract** | Pure domain logic, parsers, validators, JSON/ABI contracts | In-memory stubs / temp dir (avoid live TCP sockets in sandboxed unit tests) | Every commit (`≥ 70%` core coverage) |
| **2. Headless Protocol Flows** | End-to-end core + DB + disk + API/CLI/MCP flows without GUI | Real core + isolated temp data dir + in-memory fault transport | Every PR / release |
| **3. Mock UI Wiring UAT** | Real UI views + state bindings + responsive desktop/compact rendering + screenshot sweep | In-memory mock bridge or deterministic mock server | Every PR / release |
| **4. Real-Backend UI UAT** | Real packaged app against real local/live backends in throwaway data dir | Real backends (isolated from user's live data dir) | Pre-release / manual dispatch |

## Key Engineering Rules

- **Isolate OS-specific tests with build tags or platform helpers** (never assert POSIX file permission bits directly on Windows).
- **Use in-memory transports (`http.RoundTripper` / fake clients)** for Layer 1 unit tests so they run offline and deterministically inside strict sandboxes.
- **Lock API & FFI contracts with automated drift tests** verifying frontend JSON keys or native bindings match backend structs 1-to-1.
- **Assert zero runtime regressions in Layer 3/4 UI UAT:** `0` JS exceptions, `0` console errors, `0` failed API calls, `0px` overflow at desktop (`1320×860`) and compact (`980×660`), plus unseeded empty-state actionability.

## Branches

### Branch A — Verify Changes Before Commit / Release
1. Run Layer 0 + Layer 1 for touched packages first; fix all reported failures before re-running.
2. Run Layer 2 contract & headless flows when crossing API, storage, or FFI boundaries.
3. Run Layer 3 UI wiring / headless browser UAT whenever UI assets, views, or JSON contracts change.
- **Done when:** Every touched layer passes cleanly with zero skipped assertions or warnings masking errors.

### Branch B — Bootstrap Testing Trophy in a New Repo
Read [reference/TESTING_PRINCIPLES_TEMPLATE.md](reference/TESTING_PRINCIPLES_TEMPLATE.md) and adapt it into `docs/TESTING_PRINCIPLES.md` with repo-specific Makefile/script commands for each layer.
- **Done when:** `docs/TESTING_PRINCIPLES.md` defines runnable commands for Layers 0–4 and is referenced from `AGENTS.md`.

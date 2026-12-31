---
name: ensemble-review
description: Run a 3-specialist parallel ensemble review to stress-test a feature, UX flow, architecture, or release candidate. Use when asked to "run an ensemble", "review with ensemble", stress-test a subsystem before release, or uncover hidden P0/P1 UX, backend, and cross-platform parity traps.
---

# 3-Specialist Ensemble Review

Runs three independent read-only specialist subagents in parallel against the actual codebase, then synthesizes their findings into a deduplicated, prioritized action plan.

## Step 1 — Scope the Target

Identify the exact subsystem, user journey, or release candidate being reviewed and the relevant code paths (backend, frontend/native UI, tests, docs).

- **Done when:** Target entry points and files for each specialist are named concretely.

## Step 2 — Launch 3 Parallel Specialists

Invoke three `research` subagents simultaneously with distinct roles and zero overlap in blind spots:

1. **Everyday User UX Simplifier**
   - Audits from the perspective of a non-technical first-time user.
   - Probes entry-point clarity, mental-model traps, post-click feedback, silent failures, and technical jargon.
   - Demands exact file/line citations and plain-English replacements.
2. **Architecture & Backend Auditor**
   - Traces real-world user inputs end-to-end through actual code paths (never guesses).
   - Probes edge-case inputs, validation gaps, silent data corruption, duplicate handling, concurrency/races, and error classification.
   - Demands exact file/line citations and targeted backend fixes.
3. **Cross-Platform Parity & KPI Auditor**
   - Measures the surface against UX KPI budgets (or `ux-kpi-audit` defaults: `VCD`, `C2V`, `IA-Depth`, `PCR`, `CPPI`, compact viewport clipping/overflow).
   - Probes state-reset bugs, focus/keyboard traps, double-click races, platform drift, and telemetry blind spots.
   - Demands exact file/line citations and checkable fixes.

Wait for all three specialists to report before synthesizing.

- **Done when:** All three specialist reports have returned with verified file/line citations.

## Step 3 — Synthesize & Propose Decision Options

Deduplicate overlapping findings and present a concise report with:

1. **KPI / Health Snapshot Table** — Current measurements vs. targets/gates, highlighting breaches.
2. **Prioritized Findings (`P0` / `P1` / `P2`)**:
   - **P0:** Broken everyday flows, data corruption, silent failures, state leaks, or CI/KPI gate breaches.
   - **P1:** High-value reliability hardening, jargon cleanup, and cross-platform parity gaps.
   - **P2:** Polish, keyboard shortcuts, and observability improvements.
3. **2–3 Numbered Action Options** (e.g., Fix P0+P1 now / Fix P0+P1+stretch feature / Fix P0 now and log P1 to backlog) with a clear recommendation.

Wait for user direction before editing code unless the user explicitly asked to fix findings immediately.

- **Done when:** The user has a clear, deduplicated P0/P1/P2 scorecard and concrete options to act on.

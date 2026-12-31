---
name: ux-kpi-audit
description: Audit, simplify, or design UI/UX using measurable KPI budgets (VCD, C2V, IA-Depth, PCR, CPPI, compact overflow) and progressive disclosure. Use when asked to simplify a UI, reduce clicks or submenus, enforce UX KPIs, check cross-platform parity, or bootstrap a UX usability framework doc in a new repo.
---

# Measurable UX/UI KPI Audit & Simplification

Grounds UI/UX simplification decisions in objective budgets rather than taste.

## Core Tier A Budgets (Hard Gates)

| Metric | Target | Hard Gate |
| :--- | :---: | :---: |
| **VCD** (Viewport Control Density) | `≤ 18` std · `≤ 24` data-entry | `≤ 24` std · `≤ 30` data-entry · `≤ 12` modals/popovers · `≤ 5` header |
| **C2V** (Clicks-to-Value) | Daily mean `≤ 4.0` · Overall `≤ 4.5` | Daily JTBD `≤ 6` · Onboarding `≤ 8` |
| **IA-Depth** (Navigation Depth) | Mean `≤ 2.5` · Max `≤ 3` | `≤ 3` levels (`≤ 2` tab layers; `0` nested disclosures) |
| **PCR** (Primary CTA Clarity) | `1` primary CTA per pane | `≤ 1` primary CTA per pane/card; `0` duplicate semantic buttons |
| **Overflow & Hit Targets** | `0px` overflow · `0` clips | `0px` overflow at desktop (`1320×860`) and compact (`980×660`) |
| **Empty-State Actionability** | `100%` actionable | Every empty view & error banner offers a 1-click setup/recovery CTA |
| **CPPI** (Cross-Platform Parity) | `≥ 85%` core workflows | Freeze single-platform UI depth if `CPPI < 70%` |

## Branches

### Branch A — Audit & Simplify an Existing Screen or Flow
1. Measure current `VCD`, `C2V`, `IA-Depth`, `PCR`, `CPPI`, jargon count, and compact viewport layout across all target platforms.
2. Apply the deterministic decision rules:
   - **Breach on any Tier A gate → Simplify:** unify fragmented modals, move optional knobs into one collapsed disclosure, invert field order to put the user's primary input first, auto-detect types/defaults, and replace jargon with everyday verbs.
   - **`VCD` at 85–100% of gate → Progressive-disclose:** demote secondary actions into `···` overflow menus or collapsed disclosures.
   - **Repeating row CTAs → Secondary styling:** reserve primary accent strictly for the single main action in the pane (`PCR ≤ 1`).
3. Present a Before → After KPI table alongside the changes and verify with automated UI/compact-viewport checks.
- **Done when:** Every targeted breach passes its gate across all platforms with zero compact overflow.

### Branch B — Bootstrap a Usability Framework in a Repo
Read [reference/UX_USABILITY_FRAMEWORK_TEMPLATE.md](reference/UX_USABILITY_FRAMEWORK_TEMPLATE.md) and adapt it into the repo's `docs/UX_USABILITY_FRAMEWORK.md` with project-specific JTBDs, Tier A CI checks, and Tier B structural telemetry KPIs.
- **Done when:** `docs/UX_USABILITY_FRAMEWORK.md` exists in the repo and is linked from the project's `AGENTS.md`.

# UX/UI Usability Framework (Template)

Replace bracketed placeholders with project-specific views, platforms, and core Jobs-to-Be-Done (JTBDs).

## Tier A — Automated CI UX Budgets

| Budget Metric | Measurement | Target | Hard CI Gate |
| :--- | :--- | :---: | :---: |
| **1. Viewport Control Density (`VCD`)** | Visible interactive controls in active pane (excluding global shell and repeating table rows) | `≤ 18` std · `≤ 24` data-entry | `≤ 24` std · `≤ 30` data-entry · `≤ 12` modals · `≤ 5` header |
| **2. Clicks-to-Value (`C2V`)** | Clicks/discrete inputs from default landing to persisted task completion | Daily `≤ 4.0` · Overall `≤ 4.5` | Daily `≤ 6` · Onboarding `≤ 8` |
| **3. Navigation Depth (`IA-Depth`)** | `Sidebar + Sub-Tab + Modal/Disclosure` | Mean `≤ 2.5` · Max `≤ 3` | `≤ 3` total (`≤ 2` tab layers; `0` nested disclosures) |
| **4. Primary CTA Clarity (`PCR`)** | Primary-accent buttons visible per pane/card | `1` per pane | `≤ 1` per pane; `0` duplicate semantic actions |
| **5. Inner Overflow & Hit Targets** | Non-table elements with `scrollWidth > clientWidth + 2` or clipping at desktop (`1320×860`) and compact (`980×660`) | `0px` overflow | `0px` overflow · `0` clipped/overlapping buttons |
| **6. Empty-State Actionability** | Unseeded fresh-workspace sweep | `100%` actionable | Every empty screen & error banner has a 1-click CTA |
| **7. Cross-Platform Parity (`CPPI`)** | `(Core Workflows at Parity / Total Core Workflows) × 100%` | `≥ 85%` | Freeze single-platform feature depth if `< 70%` |

## Tier B — Privacy-Safe Structural Telemetry KPIs

Compute strictly from structural spans (zero PII, zero user content):
1. **Clicks-to-Complete (`p50 / p95`)** — Green: `p50 ≤ Budget`; Red: `p50 > Budget + 1`.
2. **Task Completion Time (`p50 / p95`)** — Green: `p50 ≤ 15s` (quick tasks); Red: `p50 > 2×` target.
3. **Navigation Backtrack Rate** — `A → B → A` with dwell `≤ 5s` and `0` actions on `B`. Green: `< 8%`; Red: `> 15%`.
4. **Feature Dormancy Rate** — Weekly active sessions visiting a screen/action. Green: `≥ 25%` core; Red: `< 5%`.
5. **Error-Interrupted Flow & Recovery** — Flows ending in error and `%` recovered within 60s. Green: `< 3%` error, `≥ 70%` recovery.
6. **Time-to-First-Value (`TTFV`)** — First session start to first completed core value action. Green: `p50 ≤ 3 min`.

## Core JTBDs to Track

1. `[JTBD 1 — Daily primary action]` — Budget: `≤ 3` clicks
2. `[JTBD 2 — Content/data intake]` — Budget: `≤ 4` clicks
3. `[JTBD 3 — First-time onboarding]` — Budget: `≤ 7` clicks

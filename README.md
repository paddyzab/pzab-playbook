# pzab-playbook

Reusable Antigravity plugin capturing our product-engineering operating system across projects.

## Live Bidirectional Setup (Single Source of Truth)

Antigravity mounts `plugins/pzab-playbook/` **directly from this Git repository** via `~/.gemini/config/plugins.json` — zero duplicate copies and zero sync drift:

- **Repo → Live Plugin:** Any `git pull` or edit in `plugins/pzab-playbook/` is picked up live by Antigravity on the next turn.
- **In-Flight Work → Repo:** While building any project, ask the agent to *"capture this into pzab-playbook"* (triggers the `playbook-sync` skill). It edits `plugins/pzab-playbook/` directly in place, runs `make validate`, and commits cleanly here.

### Install on Any Machine

```bash
git clone git@github.com:paddyzab/pzab-playbook.git ~/Projects/pzab-playbook
cd ~/Projects/pzab-playbook
make install-local
make validate
```

### Included Components

- **`rules/AGENTS.md`** — Always-on engineering hygiene (atomic multi-layer commits, push discipline, privacy/secret guardrails, progressive disclosure, live playbook evolution).
- **`skills/ensemble-review`** — 3-specialist parallel review (Everyday User UX, Backend/Architecture, Cross-Platform Parity & KPIs).
- **`skills/ux-kpi-audit`** — Measurable UX KPI audits (`VCD`, `C2V`, `IA-Depth`, `PCR`, `CPPI`, `0px` compact overflow) + starter template.
- **`skills/testing-trophy`** — 4-layer Testing Trophy verification + starter template.
- **`skills/release-cut`** — Quota-safe SemVer release cutoffs, tag/push discipline, and GitHub Release verification.
- **`skills/roadmap-triage`** — Daily GitHub Roadmap kickoffs, beta user feedback triage, and clean wrap-ups.
- **`skills/playbook-sync`** — Live in-flight lesson capture and bidirectional Git sync.

### Commands

```bash
make install-local   # Mount ~/Projects/pzab-playbook/plugins in ~/.gemini/config/plugins.json
make validate        # Validate plugin.json schema, all SKILL.md frontmatter, logo & collision check
make status          # Show git status, recent commits & live mount config
make sync            # Pull --rebase from origin and re-validate
```

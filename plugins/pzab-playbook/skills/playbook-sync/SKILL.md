---
name: playbook-sync
description: Update, evolve, or sync the pzab-playbook plugin bidirectionally between live in-flight work and its canonical Git repository (~/Projects/pzab-playbook). Use when asked to capture a new workflow or lesson into the playbook, refine a playbook rule or skill while building another project, pull or push playbook updates, or verify live plugin wiring.
---

# Live Bidirectional Playbook Sync & Evolution

`pzab-playbook` uses a **single-source-of-truth mount**: Antigravity loads `~/Projects/pzab-playbook/plugins/pzab-playbook/` live via `~/.gemini/config/plugins.json`. There is no duplicate copy in `~/.gemini/config/plugins/`, so repo edits and in-flight edits are always the exact same files.

## Canonical Paths
- **Repo root:** `~/Projects/pzab-playbook`
- **Live plugin dir:** `~/Projects/pzab-playbook/plugins/pzab-playbook`
- **Global mount config:** `~/.gemini/config/plugins.json`

## Branches

### Branch A — Capture an In-Flight Lesson (Active Project → Playbook Repo)
1. Decide placement using the information hierarchy:
   - Short always-on invariant → `plugins/pzab-playbook/rules/AGENTS.md` (keep concise; avoid bloat).
   - Procedure refinement → existing `plugins/pzab-playbook/skills/<name>/SKILL.md`.
   - Distinct new multi-step workflow → new `plugins/pzab-playbook/skills/<new-name>/SKILL.md` (plus `reference/` for heavy templates).
2. Strip project-specific names, paths, and credentials so the rule or skill stays 100% portable across repos.
3. Edit the file directly inside `~/Projects/pzab-playbook/plugins/pzab-playbook/`.
4. Run validation:
   ```bash
   make -C ~/Projects/pzab-playbook validate
   ```
5. Review `git -C ~/Projects/pzab-playbook diff --stat` and commit atomically in `~/Projects/pzab-playbook` (push to remote only when the user asks).
- **Done when:** Validation passes, the change is committed cleanly in `~/Projects/pzab-playbook`, and the updated skill/rule is immediately active for the next turn.

### Branch B — Pull Updates From Repo (Playbook Repo → Live Environment)
1. Check `make -C ~/Projects/pzab-playbook status`.
2. If uncommitted in-flight edits exist, ask whether to commit them first before pulling.
3. Pull and validate:
   ```bash
   make -C ~/Projects/pzab-playbook sync
   ```
- **Done when:** Repo is fast-forwarded/rebased cleanly and `make validate` exits 0.

### Branch C — Wire or Repair Local Live Mount
1. Run:
   ```bash
   make -C ~/Projects/pzab-playbook install-local && make -C ~/Projects/pzab-playbook validate
   ```
2. Confirm `~/.gemini/config/plugins.json` lists `~/Projects/pzab-playbook/plugins` and no colliding copy exists at `~/.gemini/config/plugins/pzab-playbook`.
- **Done when:** Single live mount is verified with zero duplicate-name collisions.

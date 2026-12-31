---
name: roadmap-triage
description: Run daily roadmap kickoffs, triage beta user feedback into prioritized GitHub Issues and Projects v2, and wrap up sessions cleanly. Use when asked to "review objectives for today", "add items for tomorrow", "triage user feedback", or "sync backlog to GitHub".
---

# Daily Roadmap & Beta Feedback Triage

Turns raw beta feedback and session goals into structured, prioritized GitHub Issues linked to the repository's GitHub Project board.

## Step 1 — Preflight & Privacy Gate
1. Verify `gh auth status` (confirm `project` scope when updating Projects v2).
2. Detect the active repo (`gh repo view --json nameWithOwner,isPrivate`).
   - If the repo is **public**, omit any private user data, personal health metrics, credentials, or local paths.
3. Check open issues (`gh issue list --state open --limit 50`) to prevent duplicates.
- **Done when:** Auth, repo visibility, and existing open issues are confirmed.

## Step 2 — Execute the Matching Branch

### Branch A — Daily Kickoff ("Review objectives for today")
1. Inspect open issues and project board status (`Todo` / `In Progress`).
2. Group actionable work into 2–3 logical vertical tracks (P0 bugs first, then high-leverage user value, then polish/tech debt).
3. Present a concise prioritized menu and ask which track to start first.

### Branch B — Triage Beta Feedback or Tomorrow's Items
1. Split each raw user note into a discrete, testable issue (merge tightly coupled sub-bullets like a screenshot + timeout for the same control into one cohesive issue).
2. Write clean markdown bodies (Context, Goals, Acceptance Criteria) into temporary files and pass `--body-file` to `gh issue create` (avoids shell backtick/quote expansion bugs).
3. Apply consistent labels (`bug` / `enhancement`, domain/component label).
4. Link every newly created issue to the repo's GitHub Project v2 board (discover project ID and `Status`/`Lane` field IDs via GraphQL if not already documented in the repo's workspace skill) and set `Status = Todo`.

### Branch C — End-of-Day Wrap-Up
1. Verify `git status` is clean, all local commits are verified, and closed issues have concise outcome comments (commit SHA + test verification).
2. Report the summary table of completed vs. remaining open issues.

## Completion Criteria
- Every newly triaged item has a GitHub Issue URL, labels, acceptance criteria, and project-board status reported in a compact summary table.

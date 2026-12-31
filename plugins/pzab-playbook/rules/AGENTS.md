# PZAB Engineering Playbook Rules

## Commit & Delivery Hygiene
- Split multi-layer features into logically isolated, atomic commits (e.g., core domain + unit tests, API/bridge layer, UI views + UI tests) so every commit compiles cleanly with passing tests for its touched layer.
- Keep commit titles concise, imperative, and strictly under 70 characters; reference tracked issues (`#<n>` on intermediate commits, `Closes #<n>` on the completing commit).
- Push to remote only when explicitly requested by the user.

## Verification & Quality
- Verify every behavior change at the narrowest fast layer first, then run the repo's build, race/vet, and UI UAT gates before declaring work ready for release.
- Treat cross-platform parity, compact viewport overflow (`0px`), and zero runtime console/API errors as release blockers.

## UX & Product Discipline
- Prefer progressive disclosure, smart defaults, and plain everyday language over exposing engineering jargon or configuration knobs upfront.
- When requirements or product trade-offs have real ambiguity, propose concrete numbered options with a clear recommendation before implementing.

## Privacy & Safety
- Confirm repository visibility is private before posting personal, sensitive, or customer data to GitHub Issues or PRs.
- Keep `.env` files, auth tokens, local databases, and personal data out of git commits and issue bodies.

## Live Playbook Evolution
- Canonical plugin source lives at `~/Projects/pzab-playbook/plugins/pzab-playbook/` (mounted live via `~/.gemini/config/plugins.json`). When capturing reusable cross-project lessons in-flight, update that repo directly with the `playbook-sync` skill so live behavior and Git stay in sync.

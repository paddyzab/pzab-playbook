---
name: release-cut
description: Cut a SemVer release cleanly with pre-release verification, version bumps, CI quota-safe tagging/pushing, GitHub Release verification, and optional local install. Use when asked to "cut a release", "bump version", "release X.Y.Z", or "push and release".
---

# Clean SemVer Release Cutoff

Executes a disciplined, quota-safe release from a verified working tree to a live GitHub Release.

## Step 1 — Pre-Release Audit
1. Check `git status` (working tree clean) and `git log origin/main..HEAD --oneline` (confirm every commit is atomic and issue links are intact).
2. Confirm the full Testing Trophy (static/cross-compile, unit tests, contract/headless flows, and UI UAT) passed on the current HEAD.
3. Search the repo for all occurrences of the previous version string (`VERSION`, UI fallback strings, manifests) so none stay stale.
- **Done when:** Working tree is clean, test gates are green, and every version reference is located.

## Step 2 — Bump Version & Tag
1. Update `VERSION` and any UI/manifest fallback version strings to `X.Y.Z`.
2. Re-run syntax/version package checks.
3. Commit with `Bump VERSION to X.Y.Z [skip ci]` (prevents double-running `ci.yml` when pushing alongside a release) and create an annotated tag `git tag -a vX.Y.Z -m "Release vX.Y.Z"`.
- **Done when:** Version bump commit and annotated tag `vX.Y.Z` exist locally.

## Step 3 — Push & Trigger Release Workflow
1. Push branch and tag only after explicit user confirmation: `git push origin main vX.Y.Z`.
2. **Important GitHub Actions gotcha:** `[skip ci]` on the tagged commit also skips `on: push: tags:` workflows. Check `gh run list --limit 5`; if `release.yml` did not trigger automatically, dispatch it cleanly via:
   ```bash
   gh workflow run release.yml --ref main -f version=X.Y.Z -f draft=false -f prerelease=false
   ```
   (Adapt workflow name/inputs to the repo's `.github/workflows/release.yml`.)
3. Watch the release run (`gh run watch <run-id> --exit-status`) until all platform jobs and release publication succeed.
- **Done when:** Release workflow completes with `success` and zero duplicate CI runs.

## Step 4 — Verify Published Release & Optional Local Install
1. Run `gh release view vX.Y.Z` to confirm the release URL, notes, checksums, and every expected platform archive are attached.
2. Confirm linked issues (`Closes #<n>`) closed automatically on GitHub.
3. If the user asks to rebuild and install locally, build the release binary/app bundle, install it to the user's app directory, and verify the installed bundle's version metadata.
- **Done when:** Release URL, asset table, and (if requested) local installed version are reported to the user.

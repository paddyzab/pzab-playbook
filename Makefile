.PHONY: install-local validate status sync

REPO_DIR := $(abspath $(dir $(lastword $(MAKEFILE_LIST))))
GLOBAL_PLUGINS_JSON := $(HOME)/.gemini/config/plugins.json

## install-local: Mount ~/Projects/pzab-playbook/plugins live in ~/.gemini/config/plugins.json
install-local:
	@python3 "$(REPO_DIR)/scripts/playbook.py" install-local

## validate: Verify plugin.json schema, skill frontmatter, logo asset, and zero collisions
validate:
	@python3 "$(REPO_DIR)/scripts/playbook.py" validate

## status: Show git status, recent commits, and live plugins.json mount
status:
	@git -C "$(REPO_DIR)" status -sb
	@echo ""
	@git -C "$(REPO_DIR)" log -n 5 --oneline 2>/dev/null || true
	@echo ""
	@echo "Live mount ($(GLOBAL_PLUGINS_JSON)):"
	@cat "$(GLOBAL_PLUGINS_JSON)" 2>/dev/null || echo "  (not installed — run make install-local)"

## sync: Pull latest remote updates (rebase) and re-validate live plugin
sync:
	@if [ -n "$$(git -C "$(REPO_DIR)" status --porcelain)" ]; then \
		echo "❌ Uncommitted in-flight playbook edits detected. Commit or stash them before syncing."; \
		git -C "$(REPO_DIR)" status -sb; \
		exit 1; \
	fi
	@git -C "$(REPO_DIR)" pull --rebase
	@$(MAKE) -C "$(REPO_DIR)" validate

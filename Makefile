.DEFAULT_GOAL := help
.PHONY: help sync hooks fmt fmt-check lint typecheck test docs-check check

UV_RUN := uv run --locked

help: ## List targets
	@awk -F':.*## ' '/^[a-z-]+:.*## / {printf "  %-12s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

sync: ## Install the locked dependencies
	uv sync --locked

hooks: ## Point git at the tracked hooks in .githooks
	git config core.hooksPath .githooks

fmt: ## Format Python code
	$(UV_RUN) ruff format

fmt-check: ## Fail if Python code is not formatted
	$(UV_RUN) ruff format --check

lint: ## Lint Python code
	$(UV_RUN) ruff check

typecheck: ## Type check Python code
	$(UV_RUN) ty check

test: ## Run the tests
	$(UV_RUN) pytest -q

# The pattern is built with printf so that this file holds no em dash itself.
docs-check: ## Fail if a tracked file contains an em dash
	@if git ls-files -z | xargs -0 grep -n -I "$$(printf '\342\200\224')"; then \
		echo "docs-check: em dash found, see AGENTS.md" >&2; exit 1; \
	fi

check: fmt-check lint typecheck test docs-check ## Everything CI runs

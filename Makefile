# ─── Data Platform Foundation Library ─────────────────────────────
# Shared Python library used across all Data Mesh domain repositories.

.DEFAULT_GOAL := help
SHELL := /bin/bash

PYTHON  := python3
PIP     := pip
PYTEST  := pytest

WHEEL_DIR := dist

# ─── Help ────────────────────────────────────────────────────────

.PHONY: help
help: ## Show available commands
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-24s\033[0m %s\n", $$1, $$2}'

# ─── Development ─────────────────────────────────────────────────

.PHONY: install
install: ## Install in editable mode with dev dependencies
	$(PIP) install -e ".[dev]"

.PHONY: test
test: ## Run unit tests with coverage
	$(PYTEST) tests/ -v --tb=short --cov=dp_foundation --cov-report=term-missing

.PHONY: lint
lint: ## Run linters (ruff)
	ruff check src/ tests/
	ruff format --check src/ tests/

.PHONY: format
format: ## Auto-format code with ruff
	ruff format src/ tests/
	ruff check --fix src/ tests/

.PHONY: typecheck
typecheck: ## Run mypy type checking
	mypy src/dp_foundation/

# ─── Build ───────────────────────────────────────────────────────

.PHONY: build
build: ## Build the .whl distribution
	rm -rf $(WHEEL_DIR)
	$(PYTHON) -m build --wheel --outdir $(WHEEL_DIR)

.PHONY: clean
clean: ## Remove build artifacts and caches
	rm -rf $(WHEEL_DIR) build *.egg-info src/*.egg-info
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true

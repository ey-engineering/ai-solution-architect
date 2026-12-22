# Every command runs in Docker; only Docker and make are needed on the host.

COMPOSE := docker compose
DASHBOARD_PORT ?= 8000
export HOST_UID := $(shell id -u)
export HOST_GID := $(shell id -g)
export DASHBOARD_PORT

.DEFAULT_GOAL := help
.PHONY: help build run start stop restart logs status test lint format check shell clean

help: ## List the available commands
	@awk 'BEGIN {FS = ":.*## "} /^[a-z-]+:.*## / {printf "  make %-8s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

build: ## Build the runtime and development images
	$(COMPOSE) --profile dev build

run: output ## Generate, classify and summarise the tickets into ./output
	$(COMPOSE) run --rm --build pipeline

start: run ## Run the pipeline, then serve the dashboard in the background
	$(COMPOSE) up --detach dashboard
	@echo "Dashboard: http://localhost:$(DASHBOARD_PORT)/dashboard.html"
	@echo "Summary:   http://localhost:$(DASHBOARD_PORT)/summary.md"

stop: ## Stop the dashboard and remove its container
	$(COMPOSE) --profile dev down --remove-orphans

restart: stop start ## Stop, then start again

logs: ## Follow the dashboard server's logs
	$(COMPOSE) logs --follow dashboard

status: ## Show the running containers
	$(COMPOSE) ps

test: ## Run the test suite
	$(COMPOSE) run --rm --build dev pytest

lint: ## Check code style and quality
	$(COMPOSE) run --rm --build dev sh -c "ruff check src tests && ruff format --check src tests"

format: ## Reformat the code (writes into ./src and ./tests)
	$(COMPOSE) run --rm --build --user "$(HOST_UID):$(HOST_GID)" \
		-v "$(CURDIR)/src:/app/src" -v "$(CURDIR)/tests:/app/tests" \
		dev sh -c "ruff check --fix src tests && ruff format src tests"

check: lint test ## Run lint and tests, as before a commit

shell: ## Open a shell in the development image
	$(COMPOSE) run --rm --build dev sh

clean: ## Stop everything, delete ./output and the lab's images
	$(COMPOSE) --profile dev down --remove-orphans --rmi local
	rm -rf output

output:
	mkdir -p output

# Every command runs in Docker; only Docker and make are needed on the host.

COMPOSE := docker compose
VIEWER_PORT ?= 8002
export HOST_UID := $(shell id -u)
export HOST_GID := $(shell id -g)
export VIEWER_PORT

.DEFAULT_GOAL := help
.PHONY: help build run start stop restart logs status test lint format check shell clean

help: ## List the available commands
	@awk 'BEGIN {FS = ":.*## "} /^[a-z-]+:.*## / {printf "  make %-8s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

build: ## Build the runtime and development images
	$(COMPOSE) --profile dev build

run: output ## Count the evidence in customers.csv into ./output
	$(COMPOSE) run --rm --build evidence

start: run ## Count the evidence, then serve the deck in the background
	$(COMPOSE) up --detach viewer
	@echo "Deck:     http://localhost:$(VIEWER_PORT)/deck.html"
	@echo "Evidence: http://localhost:$(VIEWER_PORT)/evidence.md"

stop: ## Stop the viewer and remove its container
	$(COMPOSE) --profile dev down --remove-orphans

restart: stop start ## Stop, then start again

logs: ## Follow the viewer's logs
	$(COMPOSE) logs --follow viewer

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

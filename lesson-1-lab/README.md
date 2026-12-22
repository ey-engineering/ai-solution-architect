# Lesson 1 lab: support ticket triage

## Task

A support team receives hundreds of customer messages and has no clear picture of them: how many of each kind, from which channel, and what to fix first. The lab builds a small pipeline that:

1. Generates 100 sample customer messages into `customers.csv` (`id`, `customer_name`, `date`, `channel`, `message`).
2. Classifies each message by inferring its category from the text, not from a stored label, and adds a `category` column.
3. Writes `summary.md` for a product manager: the count per category and three recommendations they can act on.
4. Improves the result in at least one iteration.

Improvements made beyond the first version: a fourth category (Bug report), a percentage table, a per-channel breakdown, a list of the most repeated issues, an HTML dashboard and a test suite.

## How to run

Needs only Docker (with Compose) and `make`. Every command runs in a container. From this folder:

| Command | What it does |
| --- | --- |
| `make start` | Runs the pipeline, then serves the results at <http://localhost:8000/dashboard.html> |
| `make stop` | Stops the dashboard server |
| `make run` | Runs the pipeline only: generate, classify, report |
| `make test` | Runs the test suite |
| `make lint` | Checks code style and quality with Ruff |
| `make check` | Lint and tests together |
| `make format` | Reformats the code in place |
| `make logs` / `make status` | Follows the server log / lists running containers |
| `make clean` | Stops everything, deletes `output/` and the lab's images |
| `make help` | Lists all commands |

Use another port with `make start DASHBOARD_PORT=8080`. To run one test: `docker compose run --rm --build dev pytest tests/test_classifier.py -k tie`.

The results land in `output/` (not committed): `customers.csv`, `summary.md`, `dashboard.html`, and `backups/` with a timestamped copy of the CSV taken before each classification.

### Pipeline stages

`make run` calls `python -m ticket_triage all`. The stages can also run one at a time:

```
docker compose run --rm pipeline generate --output-dir /app/output --count 100 --seed 42
docker compose run --rm pipeline classify --output-dir /app/output
docker compose run --rm pipeline report   --output-dir /app/output
```

## Design

```
src/ticket_triage/
  models.py           Ticket, Category, Channel and classification types
  generator.py        varied sample messages from templates, reproducible by seed
  classifier.py       keyword rules: the rule with most matches wins, ties go to the more urgent category
  storage.py          CSV read/write and the backup taken before any change
  analysis.py         counts by category, channel and repeated issue
  recommendations.py  three data-backed actions: largest category, top defect, channel hotspot
  summary.py          summary.md
  dashboard.py        dashboard.html (template in templates/)
  pipeline.py, cli.py the stages and the command line
tests/                unit tests per module and end-to-end sanity checks
```

- The generator knows which category each message was written for, but that label never reaches the CSV. Tests use it only to measure the classifier, which recovers it for at least 95% of a 1,000-message sample.
- The classifier only adds the `category` and `topic` columns; a test checks that every original value is unchanged, and the CSV is backed up first.
- The runtime needs only the Python standard library. Pytest and Ruff live in a separate `dev` image stage.

## What I learned

To be added.

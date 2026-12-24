# Lesson 2 lab: AI opportunity assessment

## Task

Tandem, a fictional SaaS company, is considering a fifth hire for its support team. Before deciding, its VP Customer Success wants to know how much of the work needs a person at all. The lab answers with an assessment of one process, handling a customer request from arrival to closure:

1. Collect the evidence: compare what the team says with what the 100 requests in `customers.csv` show, and record contradictions without resolving them.
2. Map the process as it really runs, then separate work time from waiting time and find the waste.
3. Turn the waste into AI opportunities and screen them.
4. Score each one for business value, complexity and rough ROI, challenge the scores as a sceptical manager would, and rank them again.
5. Place them on an impact and complexity matrix, choose one, and design its workflow with a named person approving every AI output and two measurable KPIs.
6. Combine everything into one document and a six-slide deck.

Every number is marked as data, testimony or no data. Missing numbers are asked for, never invented.

## Results

| File | What it holds |
| --- | --- |
| [`opportunity-assessment.md`](opportunity-assessment.md) | The full assessment, with a five-line summary. Start here |
| [`assessment.md`](assessment.md) | The scoring table, its parameters and what the review changed |
| [`workflow-design.md`](workflow-design.md) | The matrix, the chosen workflow before and after, and two KPIs |
| [`deck.html`](deck.html) | The six-slide deck. Move between slides with the arrow keys |
| [`Evgeny_Yurovitsky_Assesment.pdf`](Evgeny_Yurovitsky_Assesment.pdf) | The same six slides as a PDF. After changing `deck.html`, export it again: print it from Chrome, choose "Save as PDF" and turn on background graphics |

## How to run

Needs only Docker (with Compose) and `make`.

First copy `customers.csv` from the lesson 2 material into this folder. Git ignores it, together with the course's `CLAUDE.md` and the briefing in `process-notes.md`, because the repository is public and they are course material.

| Command | What it does |
| --- | --- |
| `make start` | Counts the evidence, then serves the deck at <http://localhost:8002/deck.html> |
| `make stop` | Stops the viewer |
| `make run` | Counts the evidence only and writes `output/evidence.md` |
| `make test` | Runs the test suite |
| `make lint` | Checks code style and quality with Ruff |
| `make check` | Lint and tests together |
| `make format` | Reformats the code in place |
| `make help` | Lists all commands |

Use another port with `make start VIEWER_PORT=8080`. To run one test: `docker compose run --rm --build dev pytest tests/test_repeats.py -k greeting`.

## Design

The assessment is written by hand. The `evidence` package only counts what `customers.csv` can prove, so every number marked DATA can be checked again:

```
src/evidence/
  records.py      reads and validates the export
  repeats.py      finds requests with the same text, ignoring greeting and sign-off
  metrics.py      period, customers, months, channels and categories
  crosschecks.py  compares three statements by the team with the file
  report.py       output/evidence.md
  cli.py          the command line
tests/            unit tests per module, on made-up requests
```

## What I learned

To be added.

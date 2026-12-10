# DataAnalystAgent

A lightweight orchestration layer that chains two existing LangGraph projects into a single pipeline:

1. **`data-cleaning-agent`**: LLM-driven data cleaning
2. **`eda-workflow`**: automated first-pass exploratory data analysis

Flow: **raw CSV → PII guardrail → clean data → EDA report**

## Quick look, no setup
- `docs/sample_run.txt`: one full run on `data/cafe_sales.csv`
- `docs/graph.png`: the orchestration graph (also below)
- `data_analyst_agent/orchestrator.py`: the parent graph, the file to read first

## Why this project exists

`DataAnalystAgent` demonstrates agent-to-agent orchestration without rewriting either sub-project. The parent graph handles state passing, input guardrails (PII detection), and conditional routing (e.g. blocking the pipeline when PII is found, or skipping EDA when cleaning fails).

Built on the course starter. My part: the EDA node, routing after cleaning, the graph wiring, the smoke test, the `--save-docs` flag and `DECISIONS.md`.

## Setup

### Prerequisites
- Python 3.10 or 3.11
- Poetry
- OpenAI API key (full run only; the tests need none)

### Get the code
The two sub-projects are installed from local folders next to this one, so clone all three side by side, with these folder names:

```bash
git clone https://github.com/maakadam/data-analyst-agent-start
git clone https://github.com/maakadam/data-cleaning-agent data-cleaning-agent-start
git clone https://github.com/maakadam/eda-workflow eda-first-pass/eda-workflow
```

`pyproject.toml` expects these paths. To use other folders, change the two paths there and run `poetry lock`.

### Install

```bash
cd data-analyst-agent-start
poetry install
```

Copy the example environment file and fill in your key:

```bash
cp .env.example .env
```

Then edit `.env` and set your OpenAI API key:

```bash
OPENAI_API_KEY=sk-your-key-here
```

## Run example

```bash
poetry run python example_usage.py
```

Add `--save-docs` to write the diagram to `docs/graph.png` and the printed results to `docs/sample_run.txt` (UTF-8) instead of the screen.

## Tests

`poetry run pytest` runs a smoke test without a model or API key: it checks the graph's edges and that a CSV with a PII column stops before cleaning. Needs the two sub-projects from Setup, but no API key.

## Project structure

```text
data-analyst-agent-start/
├── data/
│   └── cafe_sales.csv
├── data_analyst_agent/
│   ├── __init__.py
│   ├── guardrails.py
│   └── orchestrator.py
├── docs/
│   ├── graph.png
│   └── sample_run.txt
├── scripts/
│   └── check_credentials.py
├── tests/
│   └── test_orchestrator.py
├── .env.example
├── DECISIONS.md
├── example_usage.py
├── pyproject.toml
└── README.md
```

- **`orchestrator.py`** — parent graph: shared state, PII guardrail, cleaning and EDA nodes, and the two routing functions.
- **`guardrails.py`** — PII column detection guardrail.

## Graph visualization

Running `example_usage.py` generates a `graph.png` diagram of the orchestration graph.

![Orchestration graph](docs/graph.png)

Dashed edges are routing decisions: the PII check ends the run if a column looks like PII, and cleaning ends it if no cleaned data comes back. A sample run on `cafe_sales.csv` is in `docs/sample_run.txt`.

## LangSmith (optional)

To enable tracing, set the LangSmith variables in your `.env` file. If they are not set, the pipeline runs normally without tracing.

## Notes
- Both sub-projects are linked as **local path dependencies** in `pyproject.toml`. When you run `poetry install`, Poetry resolves them from those local paths rather than from PyPI.
- A PII guardrail runs before any LLM call and blocks the pipeline if sensitive columns are detected.
- If cleaning fails, EDA is skipped.
- Known limit: the cleaning agent adds flag columns such as `*_outlier` and `*_imputed`, and EDA analyses them like data (see the sample run). Fixes to the sub-projects are out of scope here (see `DECISIONS.md`).
- The sample run also shows 283 `Item` values still set to the placeholder `error`: the cleaning agent did not treat it as missing in that run.

# Do Flaky Test Predictors Generalise to Unseen Projects?

Course project for *Programming for Data Scientists* (PhD), International Burch University.
Author: Nurevşan Kurak

## Research question

A flaky test can pass or fail on the same code. How much does the performance of a machine
learning model that predicts flaky tests drop when it is evaluated on projects it has never
seen, compared with a random split?

## Data

The project uses the public
[FlakeFlagger dataset](https://github.com/AlshammariA/FlakeFlagger) (Alshammari et al., ICSE 2021).

- **File:** `flakiness-predicter/result/processed_data.csv` in that repository, about 6 MB
- **Size:** 22,236 tests from 24 open-source Java projects, 811 of them flaky
- **Features:** for example test length, execution time, code coverage and test smells

The raw file will be saved in `data/raw/`. It is not stored in this repository. A download
script will be added in the next milestone.

## Planned method

A Random Forest compared with a logistic regression baseline. Both are evaluated with random
cross-validation and with cross-validation grouped by project.

## Installation

You need [Git](https://git-scm.com/) and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/nurevsankurak/flaky-test-generalisation.git
cd flaky-test-generalisation
uv sync
```

`uv sync` creates the environment with the exact versions in `uv.lock`. Check that it works:

```bash
uv run python scripts/check_setup.py
uv run python -m pytest
```

## Project structure

| Folder | Contents |
|---|---|
| `data/raw/` | Original data, never edited by hand |
| `src/` | Reusable functions |
| `scripts/` | Scripts that run each step |
| `notebooks/` | Exploration only |
| `results/` | Figures and tables made by code |
| `tests/` | Tests, run with pytest |

## Use of AI tools

Claude (Anthropic) helped set up the project structure and draft this README.

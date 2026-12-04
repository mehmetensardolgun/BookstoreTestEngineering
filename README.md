# Online Bookstore testing project

Test-engineering project for a small Python bookstore (pricing + order
lifecycle). The implementation was checked against the written requirements,
three defects were found with systematic tests and fixed, and the suite was
evaluated with coverage, a mutation experiment and CI.

Run everything from this directory with Python 3.12.

## Run the final tests

    python -m pip install -r requirements.txt
    python -m pytest -v
    python -m pytest --cov=bookstore --cov-branch --cov-report=term-missing --cov-report=xml
    python tools/coverage_summary.py coverage.xml      # statement and branch % separately

Expected: 139 tests pass; statement coverage 50/50 and branch coverage 26/26.

## Layout

| Path | Purpose |
|------|---------|
| `bookstore/` | application (`pricing.py`, `orders.py`) - corrected version |
| `tests/` | final suite; `tests/test_starter.py` is the unchanged starter file |
| `tests/conftest.py` | fixtures (`shop`, `placed`) and the `req` marker |
| `docs/traceability_matrix.md` | requirement-to-test matrix (regenerate with `python tools/gen_traceability.py`) |
| `tools/mutants.py`, `tools/mutation_runner.py` | mutation experiment (never edits the working tree) |
| `experiments/coverage_only/` | coverage-driven comparison suite used in the mutation experiment |
| `flaky_demo/` | flaky-test demonstration, before and after repair |
| `evidence/` | terminal outputs, coverage XML, mutation logs, local CI logs |
| `.github/workflows/tests.yml` | CI workflow (unchanged from the starter) |

## Git history

`git log --oneline --decorate` shows the sequence: the original starter code
(tag `baseline-original`), the new test suite on top of the unchanged
implementation (tag `tests-on-original`), one commit per defect fix (D1, D2,
D3; tag `corrected`), and later additions. To inspect the original behaviour:
`git checkout baseline-original`.

## Mutation experiment

    python tools/mutation_runner.py --label myrun --out evidence

Requires the corrected code and a passing suite. It runs 43 single-change
mutants against three suites and writes `mutation_myrun.json` / `.md`.

## Notes

* Monetary values are integer cents.
* Tests carry `@pytest.mark.req("R..")` markers; `A1` is a documented design
  assumption that is not part of the written requirements.
* The CI workflow was not modified. See the report for the workflow review.

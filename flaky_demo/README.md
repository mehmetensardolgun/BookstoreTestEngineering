# Flaky / order-dependent test demonstration

Separate from the real suite (`tests/`); pytest does not collect it by default
(`pytest.ini` limits discovery to `tests/`).

* `before/test_flaky_before.py` - two kinds of instability: a module-level shared
  `Bookstore` (order dependence) and an unseeded `random.randint` quantity.
* `after/test_stable_after.py` - repaired with a fresh fixture per test and a
  seeded `random.Random`, plus explicit quantities instead of chance.
* `repeat_runs.py` - runs a target N times and records each outcome.

Reproduce (needs `pytest-randomly`, which is deliberately NOT in requirements.txt):

    python -m venv .venv-flaky
    .venv-flaky/bin/python -m pip install -r requirements.txt pytest-randomly
    .venv-flaky/bin/python flaky_demo/repeat_runs.py --python .venv-flaky/bin/python --target flaky_demo/before --runs 10
    .venv-flaky/bin/python flaky_demo/repeat_runs.py --python .venv-flaky/bin/python --target flaky_demo/before --runs 10 --plain
    .venv-flaky/bin/python flaky_demo/repeat_runs.py --python .venv-flaky/bin/python --target flaky_demo/after --runs 10

(On Windows use `.venv-flaky\Scripts\python`.)  `--plain` turns the plugin off
(file order, unseeded random); without it every run uses a printed random seed
that can be replayed with `--seeds`.

#!/usr/bin/env bash
# Local stand-in for one run of .github/workflows/tests.yml: clean clone of a
# git ref, fresh virtual environment, the same install/test/coverage commands.
# Usage: tools/local_ci.sh <git-ref> <python3.12>
set -u
REF=${1:-HEAD}
PYBIN=${2:-python3.12}
ROOT=$(git rev-parse --show-toplevel)
WORK=$(mktemp -d)
echo "== local CI run: ref=$REF  commit=$(git rev-parse --short "$REF")  date=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
git clone -q "$ROOT" "$WORK/repo" && cd "$WORK/repo" && git checkout -q "$REF"
echo "== step: setup python ($($PYBIN --version))"
$PYBIN -m venv "$WORK/venv"
echo "== step: python -m pip install -r requirements.txt"
"$WORK/venv/bin/python" -m pip install -q -r requirements.txt && echo "install ok"
echo "== step: python -m pytest -v --cov=bookstore --cov-branch --cov-report=term-missing --cov-report=xml"
"$WORK/venv/bin/python" -m pytest -v --cov=bookstore --cov-branch --cov-report=term-missing --cov-report=xml
STATUS=$?
echo "== step: upload coverage.xml (if: always)"
if [ -f coverage.xml ]; then echo "coverage.xml present ($(wc -c < coverage.xml) bytes)"; else echo "coverage.xml MISSING"; fi
echo "== job result: $([ $STATUS -eq 0 ] && echo SUCCESS || echo FAILURE) (pytest exit code $STATUS)"
rm -rf "$WORK"
exit $STATUS

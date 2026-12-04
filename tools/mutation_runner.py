"""Small, dependency-free mutation testing harness.

For every mutant in tools/mutants.py it copies the project to a temporary
directory, applies the single change there, runs each test suite with pytest
and records which tests fail.  The working tree is never modified, so no
active mutant can end up in a commit.

Usage (project root, corrected code checked out, baseline tests passing):
    python tools/mutation_runner.py --label round1 --out evidence
"""
import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from mutants import EQUIVALENT, MUTANTS  # noqa: E402

SUITES = {
    "starter": ["tests/test_starter.py"],
    "coverage_only": ["experiments/coverage_only/test_coverage_only.py"],
    "expanded": ["tests"],
}
TIMEOUT = 60
IGNORE = shutil.ignore_patterns("__pycache__", ".pytest_cache", ".git", "evidence",
                                ".coverage", "coverage.xml", "htmlcov", ".venv")


def run_pytest(workdir, paths):
    cmd = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
           "--tb=no", "-rfE", *paths]
    start = time.time()
    try:
        proc = subprocess.run(cmd, cwd=workdir, capture_output=True, text=True,
                              timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        return "timeout", [], time.time() - start
    failed = re.findall(r"^(?:FAILED|ERROR) (\S+)", proc.stdout, flags=re.M)
    if proc.returncode == 0:
        outcome = "pass"
    elif proc.returncode == 1:
        outcome = "fail"
    else:                       # 2 interrupted/collection error, 3 internal, 4 usage
        outcome = "invalid"
    return outcome, failed, time.time() - start


def apply_mutant(workdir, m):
    path = workdir / m["file"]
    lines = path.read_text().split("\n")
    line = lines[m["line"] - 1]
    if line.count(m["old"]) != 1:
        raise SystemExit(f"{m['id']}: {m['old']!r} not found exactly once on line "
                         f"{m['line']}: {line!r}")
    lines[m["line"] - 1] = line.replace(m["old"], m["new"])
    path.write_text("\n".join(lines))
    return line.strip(), lines[m["line"] - 1].strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", default="run")
    ap.add_argument("--out", default="evidence")
    args = ap.parse_args()

    results = {"label": args.label, "baseline": {}, "mutants": []}
    with tempfile.TemporaryDirectory() as tmp:
        base = pathlib.Path(tmp) / "base"
        shutil.copytree(ROOT, base, ignore=IGNORE)
        for name, paths in SUITES.items():
            outcome, failed, secs = run_pytest(base, paths)
            results["baseline"][name] = outcome
            if outcome != "pass":
                raise SystemExit(f"baseline suite {name!r} does not pass: {failed}")
        for m in MUTANTS:
            work = pathlib.Path(tmp) / m["id"]
            shutil.copytree(base, work)
            before, after = apply_mutant(work, m)
            rec = dict(m, original_line=before, mutated_line=after, suites={})
            for name, paths in SUITES.items():
                outcome, failed, secs = run_pytest(work, paths)
                rec["suites"][name] = {"outcome": outcome, "failed_tests": failed}
            shutil.rmtree(work)
            results["mutants"].append(rec)

    def classify(suite):
        counts = dict(killed=0, survived=0, equivalent=0, invalid=0, timeout=0)
        for rec in results["mutants"]:
            o = rec["suites"][suite]["outcome"]
            if o == "fail":
                cls = "killed"
            elif o == "pass":
                cls = "equivalent" if rec["id"] in EQUIVALENT else "survived"
            else:
                cls = o
            rec["suites"][suite]["class"] = cls
            counts[cls] += 1
        denom = counts["killed"] + counts["survived"]
        counts["score"] = round(100.0 * counts["killed"] / denom, 1) if denom else None
        return counts

    results["summary"] = {name: classify(name) for name in SUITES}
    out = pathlib.Path(args.out)
    out.mkdir(exist_ok=True)
    (out / f"mutation_{args.label}.json").write_text(json.dumps(results, indent=1))

    lines = [f"# Mutation results: {args.label}", "",
             "| ID | Op | File:line | Original -> mutated | Starter | Coverage-only | Expanded | Expanded killed by |",
             "|----|----|-----------|---------------------|---------|---------------|----------|--------------------|"]
    for rec in results["mutants"]:
        s = rec["suites"]
        killers = s["expanded"]["failed_tests"]
        short = ", ".join(sorted({k.split("::")[1].split("[")[0] for k in killers})[:2])
        if len(killers) > 0:
            short = f"{len(killers)} failing: {short}"
        lines.append(f"| {rec['id']} | {rec['op']} | {rec['file'].split('/')[-1]}:{rec['line']} "
                     f"| `{rec['original_line']}` -> `{rec['mutated_line']}` "
                     f"| {s['starter']['class']} | {s['coverage_only']['class']} "
                     f"| {s['expanded']['class']} | {short} |")
    lines += ["", "| Suite | Killed | Survived (non-equiv.) | Equivalent | Invalid | Timeout | Score |",
              "|-------|-------:|---------------------:|-----------:|--------:|--------:|------:|"]
    for name, c in results["summary"].items():
        lines.append(f"| {name} | {c['killed']} | {c['survived']} | {c['equivalent']} "
                     f"| {c['invalid']} | {c['timeout']} | {c['score']}% |")
    (out / f"mutation_{args.label}.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[-(len(SUITES) + 4):]))


if __name__ == "__main__":
    main()

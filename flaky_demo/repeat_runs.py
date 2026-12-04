"""Run one pytest target repeatedly and record every outcome.

    python flaky_demo/repeat_runs.py --python <venv python> --target <path> \
        --runs 10 [--seeds 1 2 3 ...]

The interpreter must have pytest-randomly installed (it shuffles the test
order and reseeds `random` for every run).  Without --seeds each run uses a
fresh random seed taken from the plugin header; with --seeds the given seeds
are replayed.
"""
import argparse
import random
import re
import subprocess


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--python", required=True)
    ap.add_argument("--target", required=True)
    ap.add_argument("--runs", type=int, default=10)
    ap.add_argument("--seeds", type=int, nargs="*")
    ap.add_argument("--plain", action="store_true",
                    help="disable pytest-randomly: file order, unseeded random")
    args = ap.parse_args()

    # fresh random seeds unless the caller replays an earlier list; the seed is
    # always printed so that any run can be reproduced exactly
    runs = args.seeds if args.seeds else [random.SystemRandom().randrange(1, 10**6)
                                          for _ in range(args.runs)]
    passed = 0
    print(f"target: {args.target}")
    print("run | seed       | result | summary line")
    print("----+------------+--------+-----------------------------")
    for i, seed in enumerate(runs, 1):
        cmd = [args.python, "-m", "pytest", "-q", "-p", "no:cacheprovider",
               "--tb=no", "-rf", args.target]
        cmd += ["-p", "no:randomly"] if args.plain else [f"--randomly-seed={seed}"]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        used = "plain" if args.plain else str(seed)
        failed_names = sorted(set(re.findall(r"^FAILED \S+::(\w+)", proc.stdout, flags=re.M)))
        summary = [l for l in proc.stdout.strip().splitlines() if " passed" in l or " failed" in l]
        ok = proc.returncode == 0
        passed += ok
        print(f"{i:3d} | {used:>10} | {'PASS' if ok else 'FAIL':6} | {summary[-1] if summary else ''}  {', '.join(failed_names)}")
    print(f"\n{passed} of {len(runs)} runs passed, {len(runs) - passed} failed")


if __name__ == "__main__":
    main()

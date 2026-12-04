"""Separate statement and branch coverage from a coverage.xml report.

The "Cover" column printed by coverage.py combines both:
    (covered statements + covered branches) / (statements + branches)
so it is neither the statement nor the branch percentage.

Usage: python tools/coverage_summary.py coverage.xml
"""
import sys
import xml.etree.ElementTree as ET


def summarize(path):
    root = ET.parse(path).getroot()
    lines_valid = int(root.get("lines-valid"))
    lines_covered = int(root.get("lines-covered"))
    br_valid = int(root.get("branches-valid"))
    br_covered = int(root.get("branches-covered"))
    return {
        "statements": lines_valid,
        "statements_covered": lines_covered,
        "statement_pct": 100.0 * lines_covered / lines_valid,
        "branches": br_valid,
        "branches_covered": br_covered,
        "branch_pct": 100.0 * br_covered / br_valid if br_valid else float("nan"),
        "combined_pct": 100.0 * (lines_covered + br_covered) / (lines_valid + br_valid),
    }


if __name__ == "__main__":
    s = summarize(sys.argv[1])
    print(f"statements: {s['statements_covered']}/{s['statements']} = {s['statement_pct']:.1f}%")
    print(f"branches:   {s['branches_covered']}/{s['branches']} = {s['branch_pct']:.1f}%")
    print(f"combined (coverage.py 'Cover' column): {s['combined_pct']:.1f}%")

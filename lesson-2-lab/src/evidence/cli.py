"""Command line: count the evidence and write the report."""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from evidence.crosschecks import cross_check
from evidence.metrics import collect_evidence
from evidence.records import InvalidSampleError, load_requests
from evidence.report import render_report


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    try:
        requests = load_requests(args.input)
    except FileNotFoundError:
        print(f"{args.input} not found. Copy it from the lesson material.", file=sys.stderr)
        return 1
    except InvalidSampleError as error:
        print(error, file=sys.stderr)
        return 1
    report = render_report(collect_evidence(requests), cross_check(requests))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report, encoding="utf-8")
    print(report)
    return 0


def _parse_args(argv: Sequence[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="evidence", description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("customers.csv"))
    parser.add_argument("--output", type=Path, default=Path("output/evidence.md"))
    return parser.parse_args(argv)

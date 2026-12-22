"""Command line entry point: python -m ticket_triage <command>."""

import argparse
import logging
from collections.abc import Sequence
from datetime import date
from pathlib import Path

from ticket_triage import pipeline

DEFAULT_COUNT = 100
DEFAULT_SEED = 42


def main(argv: Sequence[str] | None = None) -> None:
    args = _parser().parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    files = pipeline.OutputFiles(args.output_dir)

    if args.command in ("generate", "all"):
        pipeline.generate(files, count=args.count, seed=args.seed, end_date=args.end_date)
    if args.command in ("classify", "all"):
        pipeline.classify(files)
    if args.command in ("report", "all"):
        pipeline.report(files)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ticket_triage",
        description="Generate, classify and summarise customer support tickets.",
    )
    parser.add_argument(
        "command",
        choices=("generate", "classify", "report", "all"),
        help="the pipeline stage to run, or all of them in order",
    )
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    parser.add_argument("--count", type=_non_negative_int, default=DEFAULT_COUNT)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument(
        "--end-date",
        type=date.fromisoformat,
        default=date.today(),
        help="latest ticket date, as YYYY-MM-DD (default: today)",
    )
    return parser


def _non_negative_int(value: str) -> int:
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError(f"must not be negative: {value}")
    return number

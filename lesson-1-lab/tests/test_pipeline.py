"""End-to-end sanity checks: every stage, run through the command line."""

import csv
from collections import Counter

import pytest

from ticket_triage.cli import main
from ticket_triage.models import Category, Channel
from ticket_triage.pipeline import OutputFiles


@pytest.fixture
def files(tmp_path):
    main(["all", "--output-dir", str(tmp_path), "--end-date", "2026-12-21"])
    return OutputFiles(tmp_path)


def _rows(files):
    with files.tickets.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def test_csv_holds_100_complete_classified_rows(files):
    rows = _rows(files)

    assert len(rows) == 100
    assert [int(row["id"]) for row in rows] == list(range(1, 101))
    assert all(row["customer_name"] and row["message"] for row in rows)
    assert {row["channel"] for row in rows} <= {channel.value for channel in Channel}
    assert {row["category"] for row in rows} <= {category.value for category in Category}


def test_classify_keeps_every_original_value(files):
    backup = next(files.backups.iterdir())
    with backup.open(newline="", encoding="utf-8") as file:
        original = list(csv.DictReader(file))

    classified = _rows(files)

    assert [{key: row[key] for key in original[0]} for row in classified] == original


def test_summary_totals_match_the_csv(files):
    summary = files.summary.read_text(encoding="utf-8")
    counts = Counter(Category(row["category"]) for row in _rows(files))

    assert "100 customer messages" in summary
    for category in Category:
        assert f"| {category.value} | {counts[category]} |" in summary


def test_dashboard_is_written(files):
    assert "<!DOCTYPE html>" in files.dashboard.read_text(encoding="utf-8")


def test_report_before_classify_fails_with_a_clear_message(tmp_path):
    main(["generate", "--output-dir", str(tmp_path)])

    with pytest.raises(ValueError, match="missing columns"):
        main(["report", "--output-dir", str(tmp_path)])


def test_negative_count_is_rejected_by_the_command_line(tmp_path):
    with pytest.raises(SystemExit):
        main(["generate", "--count", "-5", "--output-dir", str(tmp_path)])

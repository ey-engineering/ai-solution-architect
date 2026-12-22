"""The pipeline stages, each reading and writing files in one output folder."""

import logging
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from ticket_triage import storage
from ticket_triage.analysis import build_report
from ticket_triage.classifier import KeywordClassifier
from ticket_triage.dashboard import render_dashboard
from ticket_triage.generator import generate_tickets
from ticket_triage.recommendations import recommend
from ticket_triage.summary import render_summary

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class OutputFiles:
    """Where each stage reads and writes its files."""

    folder: Path

    @property
    def tickets(self) -> Path:
        return self.folder / "customers.csv"

    @property
    def summary(self) -> Path:
        return self.folder / "summary.md"

    @property
    def dashboard(self) -> Path:
        return self.folder / "dashboard.html"

    @property
    def backups(self) -> Path:
        return self.folder / "backups"


def generate(files: OutputFiles, count: int, seed: int, end_date: date) -> None:
    labelled = generate_tickets(count=count, end_date=end_date, seed=seed)
    storage.write_tickets(files.tickets, (item.ticket for item in labelled))
    logger.info("Generated %d tickets in %s", count, files.tickets)


def classify(files: OutputFiles, classifier: KeywordClassifier | None = None) -> None:
    """Add the inferred category to every ticket, after backing up the CSV."""
    tickets = storage.read_tickets(files.tickets)
    backup_path = storage.backup(files.tickets, files.backups)
    logger.info("Backed up %s to %s", files.tickets, backup_path)
    classified = (classifier or KeywordClassifier()).classify_all(tickets)
    storage.write_classified(files.tickets, classified)
    logger.info("Classified %d tickets in %s", len(classified), files.tickets)


def report(files: OutputFiles) -> None:
    """Write the Markdown summary and the HTML dashboard from the classified CSV."""
    ticket_report = build_report(storage.read_classified(files.tickets))
    recommendations = recommend(ticket_report)
    files.summary.write_text(render_summary(ticket_report, recommendations), encoding="utf-8")
    files.dashboard.write_text(render_dashboard(ticket_report, recommendations), encoding="utf-8")
    logger.info("Wrote %s and %s", files.summary, files.dashboard)

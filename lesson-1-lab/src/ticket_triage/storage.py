"""Reads and writes tickets as CSV, and backs files up before changes."""

import csv
import shutil
from collections.abc import Iterable
from datetime import date, datetime
from pathlib import Path

from ticket_triage.models import Category, Channel, Classification, ClassifiedTicket, Ticket


class MissingColumnsError(ValueError):
    """Raised when a CSV file lacks the columns a stage needs."""

    def __init__(self, path: Path, missing: list[str]) -> None:
        super().__init__(f"{path} is missing columns: {', '.join(missing)}")
        self.missing = missing


TICKET_COLUMNS = ("id", "customer_name", "date", "channel", "message")
CLASSIFIED_COLUMNS = (*TICKET_COLUMNS, "category", "topic")


def write_tickets(path: Path, tickets: Iterable[Ticket]) -> None:
    _write_rows(path, TICKET_COLUMNS, (_ticket_row(ticket) for ticket in tickets))


def write_classified(path: Path, classified: Iterable[ClassifiedTicket]) -> None:
    rows = (
        {**_ticket_row(item.ticket), "category": item.category.value, "topic": item.topic}
        for item in classified
    )
    _write_rows(path, CLASSIFIED_COLUMNS, rows)


def read_tickets(path: Path) -> list[Ticket]:
    """Read tickets from a CSV file, ignoring any columns added by later stages."""
    return [_ticket_from_row(row) for row in _read_rows(path, TICKET_COLUMNS)]


def read_classified(path: Path) -> list[ClassifiedTicket]:
    """Read tickets that the classify stage has already labelled."""
    return [
        ClassifiedTicket(
            _ticket_from_row(row), Classification(Category(row["category"]), row["topic"])
        )
        for row in _read_rows(path, CLASSIFIED_COLUMNS)
    ]


def backup(path: Path, backup_dir: Path) -> Path:
    """Copy `path` into `backup_dir` under a timestamped name and return the copy."""
    backup_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    target = backup_dir / f"{path.stem}.{stamp}{path.suffix}"
    shutil.copy2(path, target)
    return target


def _read_rows(path: Path, required: tuple[str, ...]) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        missing = [column for column in required if column not in (reader.fieldnames or [])]
        if missing:
            raise MissingColumnsError(path, missing)
        return list(reader)


def _write_rows(path: Path, columns: tuple[str, ...], rows: Iterable[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def _ticket_row(ticket: Ticket) -> dict[str, str]:
    return {
        "id": str(ticket.id),
        "customer_name": ticket.customer_name,
        "date": ticket.date.isoformat(),
        "channel": ticket.channel.value,
        "message": ticket.message,
    }


def _ticket_from_row(row: dict[str, str]) -> Ticket:
    return Ticket(
        id=int(row["id"]),
        customer_name=row["customer_name"],
        date=date.fromisoformat(row["date"]),
        channel=Channel(row["channel"]),
        message=row["message"],
    )

"""Loading the exported customer requests."""

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path

REQUIRED_COLUMNS = ("id", "customer_name", "date", "channel", "message", "category")


class InvalidSampleError(ValueError):
    """The file is not a usable export of customer requests."""


@dataclass(frozen=True)
class CustomerRequest:
    request_id: str
    customer: str
    received: date
    channel: str
    message: str
    category: str


def load_requests(path: Path) -> list[CustomerRequest]:
    """Read the export. The file may start with a UTF-8 byte order mark."""
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        missing = [name for name in REQUIRED_COLUMNS if name not in (reader.fieldnames or [])]
        if missing:
            raise InvalidSampleError(f"{path.name} lacks the columns: {', '.join(missing)}")
        requests = [_to_request(row) for row in reader]
    if not requests:
        raise InvalidSampleError(f"{path.name} holds no requests")
    return requests


def _to_request(row: dict[str, str]) -> CustomerRequest:
    try:
        received = date.fromisoformat(row["date"])
    except ValueError as error:
        raise InvalidSampleError(f"Request {row['id']} has an invalid date") from error
    return CustomerRequest(
        request_id=row["id"],
        customer=row["customer_name"],
        received=received,
        channel=row["channel"],
        message=row["message"],
        category=row["category"],
    )

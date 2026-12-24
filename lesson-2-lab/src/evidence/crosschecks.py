"""Statements by the team that can be tested against the sample."""

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date

from evidence.records import CustomerRequest


@dataclass(frozen=True)
class Statement:
    """A count someone gave for a period, optionally limited to one channel."""

    source: str
    claim: str
    first_day: date
    last_day: date
    channel: str | None = None


@dataclass(frozen=True)
class CrossCheck:
    statement: Statement
    found: int


STATEMENTS = (
    Statement(
        source="Michal Levi, 4 August",
        claim="over 250 requests last month",
        first_day=date(2026, 7, 1),
        last_day=date(2026, 7, 31),
    ),
    Statement(
        source="Noa Sharabi, 12 August",
        claim="3 phone requests today",
        first_day=date(2026, 8, 12),
        last_day=date(2026, 8, 12),
        channel="Phone",
    ),
    Statement(
        source="Michal Levi, 16 August",
        claim="23 requests over the weekend",
        first_day=date(2026, 8, 14),
        last_day=date(2026, 8, 16),
    ),
)


def cross_check(
    requests: Sequence[CustomerRequest], statements: Sequence[Statement] = STATEMENTS
) -> list[CrossCheck]:
    return [
        CrossCheck(statement, sum(_matches(request, statement) for request in requests))
        for statement in statements
    ]


def _matches(request: CustomerRequest, statement: Statement) -> bool:
    in_period = statement.first_day <= request.received <= statement.last_day
    return in_period and statement.channel in (None, request.channel)

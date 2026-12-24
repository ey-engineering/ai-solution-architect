"""Counts and shares taken directly from the sample."""

from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date

from evidence.records import CustomerRequest
from evidence.repeats import RepeatSummary, summarize_repeats

MANUAL_CHANNELS = frozenset({"Phone", "WhatsApp"})
DAYS_PER_MONTH = 30


@dataclass(frozen=True)
class Evidence:
    total: int
    first_day: date
    last_day: date
    customers: int
    by_month: dict[str, int]
    by_channel: dict[str, int]
    by_category: dict[str, int]
    manual: int
    repeats: RepeatSummary

    @property
    def days(self) -> int:
        """Length of the period, counting both the first and the last day."""
        return (self.last_day - self.first_day).days + 1

    @property
    def monthly_rate(self) -> float:
        return self.total / self.days * DAYS_PER_MONTH


def collect_evidence(requests: Sequence[CustomerRequest]) -> Evidence:
    days = [request.received for request in requests]
    return Evidence(
        total=len(requests),
        first_day=min(days),
        last_day=max(days),
        customers=len({request.customer for request in requests}),
        by_month=dict(sorted(Counter(f"{day:%Y-%m}" for day in days).items())),
        by_channel=dict(Counter(request.channel for request in requests).most_common()),
        by_category=dict(Counter(request.category for request in requests).most_common()),
        manual=sum(request.channel in MANUAL_CHANNELS for request in requests),
        repeats=summarize_repeats(requests),
    )

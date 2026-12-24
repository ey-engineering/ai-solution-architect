"""Rendering the evidence as a markdown document."""

from collections.abc import Iterable, Mapping, Sequence

from evidence.crosschecks import CrossCheck
from evidence.metrics import Evidence


def render_report(evidence: Evidence, checks: Sequence[CrossCheck]) -> str:
    sections = [
        "# Evidence from customers.csv",
        "Every number here is DATA: counted from the file, not estimated.",
        "## Sample",
        _table(("Measure", "Value"), _sample_rows(evidence)),
        "## Requests per month",
        _counts("Month", evidence.by_month, evidence.total),
        "## Channels",
        _counts("Channel", evidence.by_channel, evidence.total),
        f"Typed in by hand (phone and WhatsApp): {_share(evidence.manual, evidence.total)}.",
        "## Categories",
        _counts("Category", evidence.by_category, evidence.total),
        "## Repeated requests",
        "Requests are compared without their greeting and sign-off.",
        _table(("Measure", "Value"), _repeat_rows(evidence)),
        "## Statements checked against the file",
        _table(("Source", "Statement", "Period", "Found in the file"), _check_rows(checks)),
    ]
    return "\n\n".join(sections) + "\n"


def _sample_rows(evidence: Evidence) -> list[tuple[str, object]]:
    return [
        ("Requests", evidence.total),
        ("First day", evidence.first_day),
        ("Last day", evidence.last_day),
        ("Days covered", evidence.days),
        ("Requests per 30 days", f"{evidence.monthly_rate:.1f}"),
        ("Different customers", evidence.customers),
    ]


def _repeat_rows(evidence: Evidence) -> list[tuple[str, object]]:
    repeats = evidence.repeats
    return [
        ("Fully identical messages", repeats.identical_messages),
        ("Different message bodies", repeats.distinct_bodies),
        ("Groups sharing a body", repeats.groups),
        ("Requests in those groups", repeats.requests_in_groups),
        ("Requests that repeat an earlier one", repeats.later_occurrences),
        ("Largest group", repeats.largest_group),
        ("Groups with the same customer twice", repeats.groups_with_same_customer),
    ]


def _check_rows(checks: Sequence[CrossCheck]) -> list[tuple[str, str, str, int]]:
    return [
        (
            check.statement.source,
            check.statement.claim,
            f"{check.statement.first_day} to {check.statement.last_day}",
            check.found,
        )
        for check in checks
    ]


def _counts(label: str, counts: Mapping[str, int], total: int) -> str:
    return _table(
        (label, "Requests"), [(name, _share(count, total)) for name, count in counts.items()]
    )


def _share(count: int, total: int) -> str:
    return f"{count} of {total} ({count / total:.0%})"


def _table(header: Sequence[str], rows: Iterable[Sequence[object]]) -> str:
    lines = [header, ["---"] * len(header), *rows]
    return "\n".join(f"| {' | '.join(str(cell) for cell in line)} |" for line in lines)

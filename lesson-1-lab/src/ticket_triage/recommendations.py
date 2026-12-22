"""Derives operational recommendations for a product manager from a report.

Each rule looks at one angle of the data (volume, repeated issues, channels) and
returns an action with the evidence behind it, so every recommendation can be
acted on and checked.
"""

from dataclasses import dataclass

from ticket_triage.analysis import TicketReport
from ticket_triage.models import Category, Channel

MIN_TICKETS_FOR_CHANNEL_INSIGHT = 5

CATEGORY_ACTIONS = {
    Category.BUG_REPORT: (
        "Run a weekly bug triage with engineering and fix the most reported defect first."
    ),
    Category.PRICING_ISSUE: (
        "Review the billing flow with finance and publish a clear pricing and refund FAQ."
    ),
    Category.FEATURE_REQUEST: (
        "Feed these requests into product discovery and share the public roadmap with customers."
    ),
    Category.SUPPORT_TICKET: (
        "Expand the help center and add in-app guides for the most frequent how-to questions."
    ),
}

OWNING_TEAMS = {
    Category.BUG_REPORT: "the engineering on-call",
    Category.PRICING_ISSUE: "the billing team",
    Category.FEATURE_REQUEST: "product management",
    Category.SUPPORT_TICKET: "first-line support",
}


@dataclass(frozen=True, slots=True)
class Recommendation:
    title: str
    evidence: str
    action: str


def recommend(report: TicketReport) -> list[Recommendation]:
    """Return up to three recommendations, most impactful first."""
    if report.total == 0:
        return []
    candidates = (
        _address_largest_category(report),
        _own_most_repeated_issue(report),
        _fix_channel_hotspot(report),
    )
    return [candidate for candidate in candidates if candidate is not None]


def _address_largest_category(report: TicketReport) -> Recommendation:
    largest = report.categories[0]
    return Recommendation(
        title=f"Reduce {largest.category.value.lower()} volume",
        evidence=f"{largest.count} of {report.total} tickets ({largest.share:.0%}) "
        f"are {largest.category.value}.",
        action=CATEGORY_ACTIONS[largest.category],
    )


def _own_most_repeated_issue(report: TicketReport) -> Recommendation | None:
    """Point at the most repeated defect, or else the top issue outside the largest category."""
    largest_category = report.categories[0].category
    defects = [topic for topic in report.topics if topic.category is Category.BUG_REPORT]
    others = [topic for topic in report.topics if topic.category is not largest_category]
    candidates = defects or others
    if not candidates:
        return None
    top = candidates[0]
    return Recommendation(
        title=f'Give "{top.topic}" a single owner',
        evidence=f"{top.count} tickets ({top.count / report.total:.0%}) report the same issue: "
        f"{top.topic} ({top.category.value}).",
        action="Assign one owner to fix the root cause, and track this issue's weekly "
        "ticket count as the KPI that proves the fix worked.",
    )


def _fix_channel_hotspot(report: TicketReport) -> Recommendation | None:
    hotspots = [
        (count / category_total, channel, category, count, category_total)
        for category, category_total in _category_totals(report).items()
        if category_total >= MIN_TICKETS_FOR_CHANNEL_INSIGHT
        for channel, count in [_busiest_channel(report, category)]
    ]
    if not hotspots:
        return None
    share, channel, category, count, category_total = max(hotspots, key=lambda item: item[0])
    return Recommendation(
        title=f"Handle {category.value.lower()} where it arrives: {channel.value}",
        evidence=f"{count} of {category_total} {category.value} tickets ({share:.0%}) "
        f"come through {channel.value}.",
        action=f"Add a {category.value} option to the {channel.value} intake that routes these "
        f"tickets straight to {OWNING_TEAMS[category]}, skipping first-line triage.",
    )


def _category_totals(report: TicketReport) -> dict[Category, int]:
    return {stat.category: stat.count for stat in report.categories}


def _busiest_channel(report: TicketReport, category: Category) -> tuple[Channel, int]:
    return max(
        ((channel, row[category]) for channel, row in report.channel_matrix.items()),
        key=lambda item: item[1],
    )

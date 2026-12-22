"""Renders the manager summary as Markdown."""

from collections.abc import Sequence

from ticket_triage.analysis import TicketReport
from ticket_triage.recommendations import Recommendation

TOP_TOPICS_SHOWN = 5


def render_summary(report: TicketReport, recommendations: Sequence[Recommendation]) -> str:
    sections = (
        "# Customer support summary",
        f"{report.total} customer messages were analysed and classified by their content.",
        _category_section(report),
        _channel_section(report),
        _topic_section(report),
        _recommendation_section(recommendations),
    )
    return "\n\n".join(sections) + "\n"


def _category_section(report: TicketReport) -> str:
    rows = [
        (stat.category.value, str(stat.count), f"{stat.share:.0%}") for stat in report.categories
    ]
    return "## Tickets by category\n\n" + _table(("Category", "Tickets", "Share"), rows)


def _channel_section(report: TicketReport) -> str:
    categories = [stat.category for stat in report.categories]
    header = ("Channel", *(category.value for category in categories), "Total")
    rows = [
        (channel.value, *(str(row[c]) for c in categories), str(report.channel_total(channel)))
        for channel, row in report.channel_matrix.items()
    ]
    return "## Tickets by channel\n\n" + _table(header, rows)


def _topic_section(report: TicketReport) -> str:
    rows = [
        (topic.topic, topic.category.value, str(topic.count))
        for topic in report.topics[:TOP_TOPICS_SHOWN]
    ]
    return "## Most repeated issues\n\n" + _table(("Issue", "Category", "Tickets"), rows)


def _recommendation_section(recommendations: Sequence[Recommendation]) -> str:
    items = [
        f"{number}. **{rec.title}.** {rec.evidence} {rec.action}"
        for number, rec in enumerate(recommendations, start=1)
    ]
    return "## Recommendations for the product manager\n\n" + "\n".join(items)


def _table(header: Sequence[str], rows: Sequence[Sequence[str]]) -> str:
    lines = [
        _table_row(header),
        _table_row(["---"] * len(header)),
        *(_table_row(row) for row in rows),
    ]
    return "\n".join(lines)


def _table_row(cells: Sequence[str]) -> str:
    return "| " + " | ".join(cells) + " |"

"""Renders a self-contained HTML dashboard of the ticket report."""

from collections.abc import Sequence
from html import escape
from importlib.resources import files
from string import Template

from ticket_triage.analysis import TicketReport
from ticket_triage.models import Category
from ticket_triage.recommendations import Recommendation

CATEGORY_COLORS = {
    Category.BUG_REPORT: "#d1495b",
    Category.PRICING_ISSUE: "#edae49",
    Category.FEATURE_REQUEST: "#00798c",
    Category.SUPPORT_TICKET: "#30638e",
}

PAGE = Template(files("ticket_triage").joinpath("templates/dashboard.html").read_text("utf-8"))


def render_dashboard(report: TicketReport, recommendations: Sequence[Recommendation]) -> str:
    return PAGE.substitute(
        total=report.total,
        tiles=_tiles(report),
        bars=_bars(report),
        channels=_channel_table(report),
        topics=_topic_table(report),
        recommendations="".join(_recommendation_item(rec) for rec in recommendations),
    )


def _tiles(report: TicketReport) -> str:
    tiles = [_tile("Total tickets", str(report.total), "#52606d")]
    tiles += [
        _tile(stat.category.value, f"{stat.count}", CATEGORY_COLORS[stat.category])
        for stat in report.categories
    ]
    return "".join(tiles)


def _tile(label: str, value: str, color: str) -> str:
    return (
        f'<div class="tile" style="--accent:{color}">'
        f'<div class="value">{escape(value)}</div><div class="label">{escape(label)}</div></div>'
    )


def _bars(report: TicketReport) -> str:
    return "".join(
        f'<div class="bar-row" style="--accent:{CATEGORY_COLORS[stat.category]}">'
        f"<span>{escape(stat.category.value)}</span>"
        f'<div class="bar-track"><div class="bar" style="width:{stat.share:.1%}"></div></div>'
        f'<span class="num">{stat.count} · {stat.share:.0%}</span></div>'
        for stat in report.categories
    )


def _channel_table(report: TicketReport) -> str:
    categories = [stat.category for stat in report.categories]
    peak = max(
        (count for row in report.channel_matrix.values() for count in row.values()), default=0
    )
    header = "".join(f'<th class="num">{escape(c.value)}</th>' for c in categories)
    rows = "".join(
        f"<tr><td>{escape(channel.value)}</td>"
        + "".join(_heat_cell(row[category], peak) for category in categories)
        + f'<td class="num"><strong>{report.channel_total(channel)}</strong></td></tr>'
        for channel, row in report.channel_matrix.items()
    )
    return (
        f'<table><thead><tr><th>Channel</th>{header}<th class="num">Total</th></tr></thead>'
        f"<tbody>{rows}</tbody></table>"
    )


def _heat_cell(count: int, peak: int) -> str:
    alpha = 0.08 + 0.5 * count / peak if peak else 0
    return f'<td class="num heat" style="--alpha:{alpha:.2f}">{count}</td>'


def _topic_table(report: TicketReport) -> str:
    rows = "".join(
        f"<tr><td>{escape(topic.topic)}</td>"
        f'<td><span class="chip" style="--accent:{CATEGORY_COLORS[topic.category]}">'
        f"{escape(topic.category.value)}</span></td>"
        f'<td class="num">{topic.count}</td></tr>'
        for topic in report.topics
    )
    return (
        '<table><thead><tr><th>Issue</th><th>Category</th><th class="num">Tickets</th></tr>'
        f"</thead><tbody>{rows}</tbody></table>"
    )


def _recommendation_item(rec: Recommendation) -> str:
    text = f"{rec.evidence} {rec.action}"
    return f"<li><strong>{escape(rec.title)}.</strong> {escape(text)}</li>"

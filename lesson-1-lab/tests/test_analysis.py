import pytest

from ticket_triage.analysis import build_report
from ticket_triage.models import Category, Channel


def test_counts_and_shares_by_category_largest_first(make_classified):
    tickets = [
        make_classified(Category.BUG_REPORT),
        make_classified(Category.BUG_REPORT),
        make_classified(Category.BUG_REPORT),
        make_classified(Category.PRICING_ISSUE),
    ]

    report = build_report(tickets)

    assert report.total == 4
    assert [(s.category, s.count) for s in report.categories[:2]] == [
        (Category.BUG_REPORT, 3),
        (Category.PRICING_ISSUE, 1),
    ]
    assert report.categories[0].share == pytest.approx(0.75)
    assert {s.category for s in report.categories} == set(Category)


def test_channel_matrix_counts_every_pair(make_classified):
    tickets = [
        make_classified(Category.BUG_REPORT, channel=Channel.CHAT),
        make_classified(Category.BUG_REPORT, channel=Channel.CHAT),
        make_classified(Category.SUPPORT_TICKET, channel=Channel.EMAIL),
    ]

    report = build_report(tickets)

    assert report.channel_matrix[Channel.CHAT][Category.BUG_REPORT] == 2
    assert report.channel_matrix[Channel.PHONE][Category.BUG_REPORT] == 0
    assert report.channel_total(Channel.CHAT) == 2


def test_topics_are_counted_most_repeated_first(make_classified):
    tickets = [
        make_classified(Category.BUG_REPORT, "Crash"),
        make_classified(Category.SUPPORT_TICKET, "Password"),
        make_classified(Category.SUPPORT_TICKET, "Password"),
    ]

    report = build_report(tickets)

    assert [(t.topic, t.count) for t in report.topics] == [("Password", 2), ("Crash", 1)]


def test_empty_input_gives_an_empty_report():
    report = build_report([])

    assert report.total == 0
    assert all(stat.share == 0 for stat in report.categories)
    assert report.topics == ()

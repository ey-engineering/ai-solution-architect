from ticket_triage.analysis import build_report
from ticket_triage.models import Category, Channel
from ticket_triage.recommendations import recommend


def _batch(make_classified, category, count, topic="Topic", channel=Channel.EMAIL):
    return [make_classified(category, topic, channel) for _ in range(count)]


def test_gives_three_recommendations_backed_by_numbers(make_classified):
    tickets = (
        _batch(make_classified, Category.SUPPORT_TICKET, 10, "How-to question")
        + _batch(make_classified, Category.BUG_REPORT, 6, "App crash", Channel.CHAT)
        + _batch(make_classified, Category.PRICING_ISSUE, 4, "Refund")
    )

    recommendations = recommend(build_report(tickets))

    assert len(recommendations) == 3
    assert all(any(ch.isdigit() for ch in rec.evidence) for rec in recommendations)


def test_first_recommendation_targets_the_largest_category(make_classified):
    tickets = _batch(make_classified, Category.PRICING_ISSUE, 5) + _batch(
        make_classified, Category.BUG_REPORT, 2
    )

    first = recommend(build_report(tickets))[0]

    assert "5 of 7" in first.evidence
    assert Category.PRICING_ISSUE.value in first.evidence


def test_most_repeated_defect_gets_an_owner(make_classified):
    tickets = (
        _batch(make_classified, Category.SUPPORT_TICKET, 9, "How-to question")
        + _batch(make_classified, Category.BUG_REPORT, 3, "Login error")
        + _batch(make_classified, Category.BUG_REPORT, 1, "Crash")
    )

    second = recommend(build_report(tickets))[1]

    assert "Login error" in second.title


def test_channel_hotspot_names_the_busiest_channel(make_classified):
    tickets = _batch(make_classified, Category.BUG_REPORT, 6, channel=Channel.PHONE)

    hotspot = recommend(build_report(tickets))[-1]

    assert Channel.PHONE.value in hotspot.title
    assert "6 of 6" in hotspot.evidence


def test_no_tickets_means_no_recommendations():
    assert recommend(build_report([])) == []

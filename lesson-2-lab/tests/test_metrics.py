from datetime import date

import pytest

from evidence.metrics import collect_evidence


def test_counts_period_channels_and_customers(make_request):
    evidence = collect_evidence(
        [
            make_request(received=date(2026, 6, 30), channel="Phone"),
            make_request(received=date(2026, 6, 1), channel="Email"),
            make_request(received=date(2026, 6, 2), channel="WhatsApp", customer="Customer B"),
        ]
    )

    assert evidence.total == 3
    assert (evidence.first_day, evidence.last_day) == (date(2026, 6, 1), date(2026, 6, 30))
    assert evidence.days == 30
    assert evidence.monthly_rate == pytest.approx(3)
    assert evidence.customers == 2
    assert evidence.manual == 2


def test_groups_months_in_calendar_order(make_request):
    evidence = collect_evidence(
        [
            make_request(received=date(2026, 7, 1)),
            make_request(received=date(2026, 7, 2)),
            make_request(received=date(2026, 6, 1)),
        ]
    )

    assert list(evidence.by_month.items()) == [("2026-06", 1), ("2026-07", 2)]

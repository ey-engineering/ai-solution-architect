from datetime import date, timedelta

import pytest

from ticket_triage.generator import DAYS_OF_HISTORY, generate_tickets

END_DATE = date(2026, 12, 21)


def test_generates_requested_number_of_tickets_with_sequential_ids():
    tickets = generate_tickets(count=100, end_date=END_DATE, seed=1)

    assert [item.ticket.id for item in tickets] == list(range(1, 101))


def test_same_seed_gives_same_tickets():
    assert generate_tickets(20, END_DATE, seed=7) == generate_tickets(20, END_DATE, seed=7)


def test_different_seeds_give_different_tickets():
    assert generate_tickets(20, END_DATE, seed=1) != generate_tickets(20, END_DATE, seed=2)


def test_dates_fall_within_history_window():
    tickets = generate_tickets(200, END_DATE, seed=3)
    earliest = END_DATE - timedelta(days=DAYS_OF_HISTORY - 1)

    assert all(earliest <= item.ticket.date <= END_DATE for item in tickets)


def test_messages_are_varied_and_fully_filled_in():
    messages = [item.ticket.message for item in generate_tickets(100, END_DATE, seed=4)]

    assert len(set(messages)) >= 50
    assert not any("{" in message or "}" in message for message in messages)


def test_every_category_appears_in_a_typical_batch():
    categories = {item.intended_category for item in generate_tickets(100, END_DATE, seed=5)}

    assert len(categories) == 4


def test_negative_count_is_rejected():
    with pytest.raises(ValueError, match="negative"):
        generate_tickets(-1, END_DATE, seed=1)

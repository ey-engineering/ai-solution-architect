import pytest

from evidence.repeats import message_body, summarize_repeats


@pytest.mark.parametrize(
    "message",
    [
        "החיפוש איטי.",
        "שלום, החיפוש איטי.",
        "החיפוש איטי. תודה רבה.",
        "בוקר טוב, החיפוש איטי. זה דחוף בשבילנו.",
    ],
)
def test_body_ignores_greeting_and_sign_off(message):
    assert message_body(message) == "החיפוש איטי."


def test_counts_repeats_across_customers(make_request):
    summary = summarize_repeats(
        [
            make_request(customer="A", message="שלום, החיפוש איטי."),
            make_request(customer="B", message="החיפוש איטי. תודה רבה."),
            make_request(customer="C", message="מה המחיר?"),
        ]
    )

    assert summary.identical_messages == 0
    assert summary.distinct_bodies == 2
    assert summary.groups == 1
    assert summary.requests_in_groups == 2
    assert summary.later_occurrences == 1
    assert summary.largest_group == 2
    assert summary.groups_with_same_customer == 0


def test_recognises_the_same_customer_asking_twice(make_request):
    summary = summarize_repeats([make_request(), make_request()])

    assert summary.identical_messages == 1
    assert summary.groups_with_same_customer == 1

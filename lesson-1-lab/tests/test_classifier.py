from datetime import date

import pytest

from ticket_triage.classifier import FALLBACK, KeywordClassifier
from ticket_triage.generator import generate_tickets
from ticket_triage.models import Category

classifier = KeywordClassifier()


@pytest.mark.parametrize(
    ("message", "expected"),
    [
        ("The mobile app crashed twice this morning.", Category.BUG_REPORT),
        ("Getting an error when uploading a photo.", Category.BUG_REPORT),
        ("Search is broken after yesterday's release.", Category.BUG_REPORT),
        ("You charged my card two times!", Category.PRICING_ISSUE),
        ("Do you offer a discount for schools?", Category.PRICING_ISSUE),
        ("I want a refund for March.", Category.PRICING_ISSUE),
        ("Would love to see a calendar view.", Category.FEATURE_REQUEST),
        ("Do you plan to integrate with HubSpot?", Category.FEATURE_REQUEST),
        ("Where can I download my data?", Category.SUPPORT_TICKET),
        ("I can't remember my password.", Category.SUPPORT_TICKET),
    ],
)
def test_classifies_hand_written_messages(message, expected):
    assert classifier.classify(message).category is expected


def test_matching_ignores_case():
    assert classifier.classify("APP CRASHES ON START").category is Category.BUG_REPORT


def test_tie_goes_to_the_more_urgent_category():
    # One how-to phrase and one defect phrase: the defect must win.
    result = classifier.classify("How do I fix this? The export is broken.")

    assert result.category is Category.BUG_REPORT


def test_stronger_match_beats_more_urgent_category():
    # Two feature phrases outweigh one pricing phrase.
    result = classifier.classify("Feature idea: please add a price filter.")

    assert result.category is Category.FEATURE_REQUEST


def test_message_without_signals_falls_back_to_support():
    assert classifier.classify("Hello, thanks for the great service.") == FALLBACK


def test_recovers_generator_intent_on_a_large_sample():
    sample = generate_tickets(1000, date(2026, 12, 21), seed=11)
    correct = sum(
        classifier.classify(item.ticket.message).category is item.intended_category
        for item in sample
    )

    assert correct / len(sample) >= 0.95

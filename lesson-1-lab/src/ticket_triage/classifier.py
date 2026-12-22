"""Infers a ticket's category from the text of its message.

Classification is rule based: each rule names a recurring topic, the category
it belongs to and the phrases that signal it. The rule with the most matching
phrases wins. Ties go to the more urgent category, so a message that is both a
question and a defect report is treated as a defect.
"""

import re
from collections.abc import Iterable
from dataclasses import dataclass, field

from ticket_triage.models import Category, Classification, ClassifiedTicket, Ticket

# Most urgent first: used to break ties between equally strong rules.
CATEGORY_PRIORITY = (
    Category.BUG_REPORT,
    Category.PRICING_ISSUE,
    Category.FEATURE_REQUEST,
    Category.SUPPORT_TICKET,
)

FALLBACK = Classification(Category.SUPPORT_TICKET, "Other question")


@dataclass(frozen=True, slots=True)
class Rule:
    """A recurring topic and the phrases that identify it."""

    category: Category
    topic: str
    phrases: tuple[str, ...]
    _patterns: tuple[re.Pattern[str], ...] = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        # A phrase matches at the start of a word, so "invoice" also matches "invoices".
        patterns = tuple(re.compile(rf"\b{re.escape(p)}", re.IGNORECASE) for p in self.phrases)
        object.__setattr__(self, "_patterns", patterns)

    def score(self, message: str) -> int:
        return sum(1 for pattern in self._patterns if pattern.search(message))


DEFAULT_RULES = (
    Rule(Category.BUG_REPORT, "App crash or freeze", ("crash", "freezes", "frozen")),
    Rule(Category.BUG_REPORT, "Error message", ("error", "exception")),
    Rule(
        Category.BUG_REPORT,
        "Feature not working",
        ("not loading", "doesn't work", "does not work", "not working", "broken", "empty file"),
    ),
    Rule(Category.PRICING_ISSUE, "Unexpected charge", ("charged", "billed twice", "overcharged")),
    Rule(Category.PRICING_ISSUE, "Price too high", ("price", "too expensive", "cost less")),
    Rule(Category.PRICING_ISSUE, "Discount request", ("discount", "coupon")),
    Rule(Category.PRICING_ISSUE, "Cancellation or refund", ("refund", "cancel my")),
    Rule(
        Category.FEATURE_REQUEST,
        "New capability",
        ("it would be great", "please add", "could you add", "feature idea", "would love"),
    ),
    Rule(Category.FEATURE_REQUEST, "Integration request", ("integrate", "integration")),
    Rule(Category.FEATURE_REQUEST, "Customization", ("customize", "customise")),
    Rule(
        Category.SUPPORT_TICKET,
        "How-to question",
        ("how do i", "how can i", "where can i", "what are the steps", "help me"),
    ),
    Rule(Category.SUPPORT_TICKET, "Account access", ("password", "account owner", "log in")),
)


@dataclass(frozen=True, slots=True)
class KeywordClassifier:
    """Classifies messages with a fixed set of keyword rules."""

    rules: tuple[Rule, ...] = DEFAULT_RULES

    def classify(self, message: str) -> Classification:
        scored = [(rule.score(message), rule) for rule in self.rules]
        matching = [(score, rule) for score, rule in scored if score > 0]
        if not matching:
            return FALLBACK
        _, best = max(matching, key=lambda item: (item[0], -_urgency_rank(item[1].category)))
        return Classification(best.category, best.topic)

    def classify_all(self, tickets: Iterable[Ticket]) -> list[ClassifiedTicket]:
        return [ClassifiedTicket(ticket, self.classify(ticket.message)) for ticket in tickets]


def _urgency_rank(category: Category) -> int:
    return CATEGORY_PRIORITY.index(category)

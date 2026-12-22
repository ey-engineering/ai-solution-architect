"""Generates realistic, varied sample customer messages.

The generator knows which category it meant for each message. That label is
kept apart from the ticket itself, so it never reaches the CSV file and can
only be used to measure how well the classifier recovers it.
"""

import random
from dataclasses import dataclass
from datetime import date, timedelta

from ticket_triage.models import Category, Channel, Ticket

FIRST_NAMES = (
    "Noa",
    "Daniel",
    "Maya",
    "Yossi",
    "Tamar",
    "Omer",
    "Shira",
    "Avi",
    "Emma",
    "Liam",
    "Olivia",
    "Lucas",
    "Sofia",
    "Ethan",
    "Mia",
    "David",
)
LAST_NAMES = (
    "Cohen",
    "Levi",
    "Mizrahi",
    "Peretz",
    "Biton",
    "Friedman",
    "Katz",
    "Smith",
    "Johnson",
    "Garcia",
    "Muller",
    "Rossi",
    "Novak",
    "Silva",
)

# Weights give the data a realistic, uneven mix instead of an even split.
CATEGORY_WEIGHTS = {
    Category.SUPPORT_TICKET: 35,
    Category.BUG_REPORT: 26,
    Category.FEATURE_REQUEST: 22,
    Category.PRICING_ISSUE: 17,
}
CHANNEL_WEIGHTS = {
    Channel.EMAIL: 32,
    Channel.CHAT: 28,
    Channel.WEB_FORM: 18,
    Channel.PHONE: 14,
    Channel.SOCIAL_MEDIA: 8,
}

TEMPLATES = {
    Category.SUPPORT_TICKET: (
        "How do I {task}? I couldn't find it in the help center.",
        "Can you help me {task}? I'm new to the product.",
        "Where can I find the {document}?",
        "I forgot my password and the reset email never arrived.",
        "I need to change the account owner to a colleague. What are the steps?",
        "How can I {task} for my whole team?",
    ),
    Category.BUG_REPORT: (
        "The app crashes every time I open the {area} page.",
        "I get error {error_code} when I try to {task}.",
        "The {area} page is not loading since the last update.",
        "Export to {file_format} produces an empty file.",
        "The save button on the {area} page doesn't work in {browser}.",
        "The {area} page freezes when I scroll through long lists.",
    ),
    Category.FEATURE_REQUEST: (
        "It would be great if you could add {feature} to the {area} page.",
        "Please add {feature}. Our team would use it every week.",
        "Any plans to integrate with {integration}? It would save us a lot of time.",
        "Could you add a way to {bulk_action} in bulk?",
        "Feature idea: let us customize the {area} page with {feature}.",
        "We would love an integration with {integration} for our daily work.",
    ),
    Category.PRICING_ISSUE: (
        "Why was I charged {amount} this month? My {plan} plan should cost less.",
        "Is there a discount for {segment}?",
        "The price of the {plan} plan went up without any notice.",
        "I was billed twice for my {plan} subscription this month.",
        "Please cancel my {plan} subscription and refund the last payment.",
        "The {plan} plan is too expensive for a team of our size.",
    ),
}

SLOT_VALUES = {
    "task": (
        "export a report",
        "invite a teammate",
        "change my email address",
        "set up notifications",
        "connect my calendar",
    ),
    "document": ("API documentation", "user guide", "data retention policy"),
    "area": ("dashboard", "reports", "settings", "calendar", "team inbox"),
    "error_code": ("500", "403", "E-1042", "TIMEOUT-7"),
    "file_format": ("CSV", "PDF", "Excel"),
    "browser": ("Safari", "Firefox", "Edge"),
    "feature": (
        "dark mode",
        "keyboard shortcuts",
        "custom fields",
        "scheduled reports",
        "a Hebrew interface",
    ),
    "integration": ("Slack", "Salesforce", "Google Calendar", "Jira"),
    "bulk_action": ("archive projects", "assign tasks", "tag contacts"),
    "amount": ("$49", "$120", "$310"),
    "plan": ("Basic", "Pro", "Business"),
    "segment": ("non-profits", "students", "annual billing", "teams over 50 users"),
}

DAYS_OF_HISTORY = 90


@dataclass(frozen=True, slots=True)
class LabelledTicket:
    """A generated ticket and the category it was written to represent."""

    ticket: Ticket
    intended_category: Category


def generate_tickets(count: int, end_date: date, seed: int) -> list[LabelledTicket]:
    """Return `count` tickets dated within the 90 days up to `end_date`.

    The same seed and end date always produce the same tickets.
    """
    if count < 0:
        raise ValueError(f"count must not be negative, got {count}")
    rng = random.Random(seed)
    return [_generate_one(ticket_id, end_date, rng) for ticket_id in range(1, count + 1)]


def _generate_one(ticket_id: int, end_date: date, rng: random.Random) -> LabelledTicket:
    category = _weighted_choice(CATEGORY_WEIGHTS, rng)
    ticket = Ticket(
        id=ticket_id,
        customer_name=f"{rng.choice(FIRST_NAMES)} {rng.choice(LAST_NAMES)}",
        date=end_date - timedelta(days=rng.randrange(DAYS_OF_HISTORY)),
        channel=_weighted_choice(CHANNEL_WEIGHTS, rng),
        message=_fill_template(rng.choice(TEMPLATES[category]), rng),
    )
    return LabelledTicket(ticket=ticket, intended_category=category)


def _weighted_choice[T](weights: dict[T, int], rng: random.Random) -> T:
    return rng.choices(list(weights), weights=list(weights.values()))[0]


def _fill_template(template: str, rng: random.Random) -> str:
    slots = {name: rng.choice(values) for name, values in SLOT_VALUES.items()}
    return template.format(**slots)

"""Domain types shared by every stage of the pipeline."""

from dataclasses import dataclass
from datetime import date
from enum import StrEnum


class Category(StrEnum):
    """What a customer message is about."""

    BUG_REPORT = "Bug report"
    PRICING_ISSUE = "Pricing issue"
    FEATURE_REQUEST = "Feature request"
    SUPPORT_TICKET = "Support/ticket"


class Channel(StrEnum):
    """Where a customer message came from."""

    EMAIL = "Email"
    CHAT = "Chat"
    PHONE = "Phone"
    WEB_FORM = "Web form"
    SOCIAL_MEDIA = "Social media"


@dataclass(frozen=True, slots=True)
class Ticket:
    """A raw customer message, as it arrives from a support channel."""

    id: int
    customer_name: str
    date: date
    channel: Channel
    message: str


@dataclass(frozen=True, slots=True)
class Classification:
    """The category of a message and the recurring topic that decided it."""

    category: Category
    topic: str


@dataclass(frozen=True, slots=True)
class ClassifiedTicket:
    """A ticket together with its inferred classification."""

    ticket: Ticket
    classification: Classification

    @property
    def category(self) -> Category:
        return self.classification.category

    @property
    def topic(self) -> str:
        return self.classification.topic

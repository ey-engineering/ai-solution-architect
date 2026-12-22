"""Turns classified tickets into the figures a manager needs."""

from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass

from ticket_triage.models import Category, Channel, ClassifiedTicket


@dataclass(frozen=True, slots=True)
class CategoryStat:
    category: Category
    count: int
    share: float


@dataclass(frozen=True, slots=True)
class TopicStat:
    """How many tickets raised the same recurring topic."""

    category: Category
    topic: str
    count: int


@dataclass(frozen=True, slots=True)
class TicketReport:
    total: int
    categories: tuple[CategoryStat, ...]
    channel_matrix: dict[Channel, dict[Category, int]]
    topics: tuple[TopicStat, ...]

    def channel_total(self, channel: Channel) -> int:
        return sum(self.channel_matrix[channel].values())


def build_report(classified: Sequence[ClassifiedTicket]) -> TicketReport:
    """Count tickets by category, channel and topic, largest first."""
    total = len(classified)
    category_counts = Counter(item.category for item in classified)
    topic_counts = Counter((item.category, item.topic) for item in classified)
    pair_counts = Counter((item.ticket.channel, item.category) for item in classified)

    categories = tuple(
        CategoryStat(category, count, count / total if total else 0.0)
        for category, count in _largest_first(category_counts, list(Category))
    )
    topics = tuple(
        TopicStat(category, topic, count)
        for (category, topic), count in sorted(
            topic_counts.items(), key=lambda item: (-item[1], item[0][1])
        )
    )
    channel_matrix = {
        channel: {category: pair_counts[(channel, category)] for category in Category}
        for channel in Channel
    }
    return TicketReport(total, categories, channel_matrix, topics)


def _largest_first[T](counts: Counter[T], order: list[T]) -> list[tuple[T, int]]:
    """Every key in `order` with its count, largest first; ties keep `order`."""
    return sorted(((key, counts[key]) for key in order), key=lambda item: -item[1])

from datetime import date

import pytest

from ticket_triage.models import Category, Channel, Classification, ClassifiedTicket, Ticket


@pytest.fixture
def make_ticket():
    def _make(
        ticket_id: int = 1,
        message: str = "How do I invite a teammate?",
        channel: Channel = Channel.EMAIL,
    ) -> Ticket:
        return Ticket(ticket_id, "Noa Cohen", date(2026, 12, 1), channel, message)

    return _make


@pytest.fixture
def make_classified(make_ticket):
    def _make(
        category: Category, topic: str = "Topic", channel: Channel = Channel.EMAIL, ticket_id=1
    ) -> ClassifiedTicket:
        return ClassifiedTicket(
            make_ticket(ticket_id, channel=channel), Classification(category, topic)
        )

    return _make

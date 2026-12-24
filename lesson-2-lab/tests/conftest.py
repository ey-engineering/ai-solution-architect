from collections.abc import Callable
from datetime import date

import pytest

from evidence.records import CustomerRequest

RequestFactory = Callable[..., CustomerRequest]


@pytest.fixture
def make_request() -> RequestFactory:
    def _make(**overrides: object) -> CustomerRequest:
        fields = {
            "request_id": "1",
            "customer": "Customer A",
            "received": date(2026, 6, 1),
            "channel": "Email",
            "message": "החיפוש איטי.",
            "category": "Support/ticket",
        }
        return CustomerRequest(**(fields | overrides))

    return _make

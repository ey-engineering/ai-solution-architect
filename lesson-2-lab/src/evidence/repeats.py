"""Finding requests that ask the same thing in the same words."""

from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass

from evidence.records import CustomerRequest

# Greetings and sign-offs vary between otherwise identical requests, so they are set aside.
GREETINGS = ("שלום, ", "היי, ", "בוקר טוב, ")
SIGN_OFFS = ("אשמח לעדכון.", "תודה רבה.", "מחכה לתשובה.", "זה דחוף בשבילנו.")


@dataclass(frozen=True)
class RepeatSummary:
    identical_messages: int
    distinct_bodies: int
    requests_in_groups: int
    groups: int
    later_occurrences: int
    largest_group: int
    groups_with_same_customer: int


def message_body(message: str) -> str:
    """Return the message without its greeting and sign-off."""
    body = message.strip()
    for greeting in GREETINGS:
        body = body.removeprefix(greeting)
    for sign_off in SIGN_OFFS:
        body = body.removesuffix(sign_off)
    return body.strip()


def summarize_repeats(requests: Iterable[CustomerRequest]) -> RepeatSummary:
    by_body: dict[str, list[CustomerRequest]] = defaultdict(list)
    messages: list[str] = []
    for request in requests:
        by_body[message_body(request.message)].append(request)
        messages.append(request.message)
    groups = [group for group in by_body.values() if len(group) > 1]
    return RepeatSummary(
        identical_messages=len(messages) - len(set(messages)),
        distinct_bodies=len(by_body),
        requests_in_groups=sum(len(group) for group in groups),
        groups=len(groups),
        later_occurrences=sum(len(group) - 1 for group in groups),
        largest_group=max((len(group) for group in by_body.values()), default=0),
        groups_with_same_customer=sum(_has_same_customer(group) for group in groups),
    )


def _has_same_customer(group: list[CustomerRequest]) -> bool:
    return len({request.customer for request in group}) < len(group)

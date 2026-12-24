from datetime import date

from evidence.crosschecks import Statement, cross_check


def test_counts_only_the_period_and_channel_of_the_statement(make_request):
    day = date(2026, 8, 12)
    statement = Statement("Noa", "3 phone requests", day, day, channel="Phone")
    requests = [
        make_request(received=day, channel="Phone"),
        make_request(received=day, channel="Email"),
        make_request(received=date(2026, 8, 13), channel="Phone"),
    ]

    (check,) = cross_check(requests, [statement])

    assert check.found == 1


def test_counts_every_channel_when_none_is_named(make_request):
    statement = Statement("Michal", "weekend", date(2026, 8, 14), date(2026, 8, 16))
    requests = [
        make_request(received=date(2026, 8, 14), channel="Phone"),
        make_request(received=date(2026, 8, 16), channel="Email"),
    ]

    (check,) = cross_check(requests, [statement])

    assert check.found == 2

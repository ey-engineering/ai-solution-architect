import pytest

from ticket_triage import storage
from ticket_triage.models import Category, Channel, Classification, ClassifiedTicket


def test_tickets_survive_a_round_trip(tmp_path, make_ticket):
    path = tmp_path / "customers.csv"
    tickets = [
        make_ticket(1, 'Quotes "inside", commas, and\na line break'),
        make_ticket(2, "שלום, יש לי שאלה", Channel.CHAT),
    ]

    storage.write_tickets(path, tickets)

    assert storage.read_tickets(path) == tickets


def test_ticket_file_has_exactly_the_agreed_columns(tmp_path, make_ticket):
    path = tmp_path / "customers.csv"
    storage.write_tickets(path, [make_ticket()])

    header = path.read_text(encoding="utf-8").splitlines()[0]

    assert header == "id,customer_name,date,channel,message"


def test_classified_tickets_survive_a_round_trip(tmp_path, make_ticket):
    path = tmp_path / "customers.csv"
    classified = [ClassifiedTicket(make_ticket(), Classification(Category.PRICING_ISSUE, "X"))]

    storage.write_classified(path, classified)

    assert storage.read_classified(path) == classified
    assert storage.read_tickets(path) == [classified[0].ticket]


def test_reading_unclassified_file_as_classified_fails_clearly(tmp_path, make_ticket):
    path = tmp_path / "customers.csv"
    storage.write_tickets(path, [make_ticket()])

    with pytest.raises(storage.MissingColumnsError, match="category, topic"):
        storage.read_classified(path)


def test_backup_copies_file_without_touching_original(tmp_path):
    original = tmp_path / "customers.csv"
    original.write_text("id\n1\n", encoding="utf-8")

    copy = storage.backup(original, tmp_path / "backups")

    assert copy.parent == tmp_path / "backups"
    assert copy.read_text(encoding="utf-8") == "id\n1\n"
    assert original.read_text(encoding="utf-8") == "id\n1\n"


def test_successive_backups_do_not_overwrite_each_other(tmp_path):
    original = tmp_path / "customers.csv"
    original.write_text("id\n", encoding="utf-8")

    first = storage.backup(original, tmp_path / "backups")
    second = storage.backup(original, tmp_path / "backups")

    assert first != second

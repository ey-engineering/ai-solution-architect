from datetime import date

import pytest

from evidence.records import InvalidSampleError, load_requests

HEADER = "id,customer_name,date,channel,message,category\n"


def test_reads_a_file_with_a_byte_order_mark(tmp_path):
    path = tmp_path / "customers.csv"
    path.write_text(HEADER + '1,לקוח,2026-05-20,Email,"שלום, תקלה.",Support/ticket\n', "utf-8-sig")

    (request,) = load_requests(path)

    assert request.request_id == "1"
    assert request.received == date(2026, 5, 20)
    assert request.message == "שלום, תקלה."


@pytest.mark.parametrize(
    ("content", "problem"),
    [
        ("id,date\n1,2026-05-20\n", "lacks the columns"),
        (HEADER, "holds no requests"),
        (HEADER + "7,A,20/05/2026,Email,text,Pricing issue\n", "Request 7 has an invalid date"),
    ],
)
def test_rejects_an_unusable_file(tmp_path, content, problem):
    path = tmp_path / "customers.csv"
    path.write_text(content, encoding="utf-8")

    with pytest.raises(InvalidSampleError, match=problem):
        load_requests(path)

from evidence.cli import main

CSV = """id,customer_name,date,channel,message,category
1,A,2026-08-12,Phone,"שלום, החיפוש איטי.",Support/ticket
2,B,2026-08-15,Email,החיפוש איטי. תודה רבה.,Support/ticket
"""


def test_writes_the_report(tmp_path):
    source = tmp_path / "customers.csv"
    source.write_text(CSV, encoding="utf-8")
    target = tmp_path / "output" / "evidence.md"

    assert main(["--input", str(source), "--output", str(target)]) == 0

    report = target.read_text(encoding="utf-8")
    assert "| Phone | 1 of 2 (50%) |" in report
    assert "| Requests that repeat an earlier one | 1 |" in report
    assert "| 3 phone requests today | 2026-08-12 to 2026-08-12 | 1 |" in report


def test_explains_a_missing_file(tmp_path, capsys):
    assert main(["--input", str(tmp_path / "customers.csv")]) == 1
    assert "Copy it from the lesson material" in capsys.readouterr().err


def test_explains_an_unusable_file(tmp_path, capsys):
    source = tmp_path / "customers.csv"
    source.write_text("id\n1\n", encoding="utf-8")

    assert main(["--input", str(source)]) == 1
    assert "lacks the columns" in capsys.readouterr().err

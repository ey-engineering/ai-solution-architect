from ticket_triage.analysis import build_report
from ticket_triage.dashboard import render_dashboard
from ticket_triage.models import Category
from ticket_triage.recommendations import Recommendation, recommend
from ticket_triage.summary import render_summary


def _report(make_classified):
    tickets = [make_classified(Category.BUG_REPORT, "Crash") for _ in range(6)] + [
        make_classified(Category.SUPPORT_TICKET, "<script>alert(1)</script>")
    ]
    return build_report(tickets)


def test_summary_has_counts_table_and_three_numbered_recommendations(make_classified):
    report = _report(make_classified)

    summary = render_summary(report, recommend(report))

    assert "| Bug report | 6 | 86% |" in summary
    assert "\n1. **" in summary
    assert "\n3. **" in summary


def test_dashboard_is_a_complete_page_with_every_category(make_classified):
    report = _report(make_classified)

    page = render_dashboard(report, recommend(report))

    assert page.startswith("<!DOCTYPE html>")
    assert page.rstrip().endswith("</html>")
    assert all(category.value in page for category in Category)


def test_dashboard_escapes_text_from_the_data(make_classified):
    report = _report(make_classified)
    rec = Recommendation("<b>title</b>", "evidence", "action")

    page = render_dashboard(report, [rec])

    assert "<script>alert(1)</script>" not in page
    assert "&lt;b&gt;title&lt;/b&gt;" in page

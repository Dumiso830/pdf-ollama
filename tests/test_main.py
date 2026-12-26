import pytest

from main import extract_info, extract_text


def test_sends_the_text_and_reads_json():
    seen = []

    def ask(prompt, model):
        seen.append((prompt, model))
        return '{"title": "Report"}'

    assert extract_info("Report 2026", "m", ask) == {"title": "Report"}
    assert "Report 2026" in seen[0][0] and seen[0][1] == "m"


def test_refuses_an_empty_document():
    with pytest.raises(ValueError):
        extract_info("  ", ask=lambda *a: "{}")


def test_reads_a_real_pdf(tmp_path):
    from pypdf import PdfWriter
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    path = tmp_path / "blank.pdf"
    writer.write(path)
    assert extract_text(path).strip() == ""

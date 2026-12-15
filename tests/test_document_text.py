"""Tests for extraction/prompt logic, using real generated PDF/DOCX bytes."""
import io
import sys
from pathlib import Path

import docx
import fitz
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from document_text import (
    MAX_PROMPT_CHARS, build_mcq_prompt, build_qa_prompt,
    build_summary_prompt, build_true_false_prompt,
    extract_docx, extract_pdf, truncate,
)


def make_pdf(pages):
    doc = fitz.open()
    for text in pages:
        page = doc.new_page()
        page.insert_text((72, 72), text)
    data = doc.tobytes()
    doc.close()
    return data


def make_docx():
    doc = docx.Document()
    doc.add_paragraph("Quarterly report")
    doc.add_paragraph("")                      # blank paragraph is skipped
    table = doc.add_table(rows=2, cols=2)
    table.rows[0].cells[0].text = "Subject"
    table.rows[0].cells[1].text = "Marks"
    table.rows[1].cells[0].text = "Physics"
    table.rows[1].cells[1].text = "92"
    buf = io.BytesIO()
    doc.save(buf)
    return buf.getvalue()


def test_extract_pdf_reads_all_pages():
    text = extract_pdf(make_pdf(["First page about mangoes",
                                 "Second page about oranges"]))
    assert "mangoes" in text and "oranges" in text


def test_extract_pdf_rejects_garbage():
    with pytest.raises(Exception):
        extract_pdf(b"this is not a pdf")


def test_extract_docx_includes_table_contents():
    """Regression: table text used to be dropped entirely."""
    text = extract_docx(make_docx())
    assert "Quarterly report" in text
    assert "Subject | Marks" in text
    assert "Physics | 92" in text


def test_extract_docx_empty_document():
    buf = io.BytesIO()
    docx.Document().save(buf)
    assert extract_docx(buf.getvalue()) == ""


def test_truncate_limits_prompt_size():
    assert len(truncate("x" * 50000)) == MAX_PROMPT_CHARS
    assert truncate(None) == ""
    assert truncate("short") == "short"


def test_qa_prompt_contains_document_and_question():
    prompt = build_qa_prompt("The capital is Paris.", "What is the capital?")
    assert "Paris" in prompt and "What is the capital?" in prompt


def test_summary_prompt_truncates_long_documents():
    prompt = build_summary_prompt("y" * 50000)
    assert len(prompt) < MAX_PROMPT_CHARS + 100


def test_mcq_prompt_asks_for_requested_count_and_format():
    prompt = build_mcq_prompt("Some document text", 7)
    assert "Create 7 multiple choice" in prompt
    assert "Correct: A/B/C/D" in prompt


def test_true_false_prompt_format():
    prompt = build_true_false_prompt("Some document text", 4)
    assert "Create 4 True/False" in prompt
    assert "Answer: True/False" in prompt

"""Document text extraction and prompt building.

Kept separate from the Streamlit UI in app.py so it can be unit-tested
without Streamlit or a Gemini API key.
"""
import io

import docx
import fitz  # PyMuPDF

MAX_PROMPT_CHARS = 12000
MAX_QUIZ_CHARS = 10000


def extract_pdf(file_bytes):
    """Extract text from every page of a PDF."""
    with fitz.open(stream=file_bytes, filetype="pdf") as doc:
        pages = [page.get_text().strip() for page in doc]
    return "\n".join(page for page in pages if page)


def extract_docx(file_bytes):
    """Extract paragraphs and table contents from a DOCX file.

    Table text was previously dropped entirely, so documents whose content
    lives in tables (timetables, mark sheets, price lists) analysed as
    nearly empty.
    """
    doc = docx.Document(io.BytesIO(file_bytes))
    lines = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    for table in doc.tables:
        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells if cell.text.strip()]
            # Merged cells repeat their text across the row; keep it once.
            deduped = list(dict.fromkeys(cells))
            if deduped:
                lines.append(" | ".join(deduped))
    return "\n".join(lines)


def truncate(text, limit=MAX_PROMPT_CHARS):
    return (text or "")[:limit]


def build_qa_prompt(text, question):
    return (
        "Answer ONLY from document:\n\n"
        f"{truncate(text)}\n\n"
        f"Question: {question}\n"
    )


def build_summary_prompt(text):
    return f"Summarize this document in simple words:\n\n{truncate(text)}\n"


def build_mcq_prompt(text, n):
    return (
        f"Create {n} multiple choice questions (MCQs) from this document.\n\n"
        "Format:\n"
        "Q: question\n"
        "A) option\n"
        "B) option\n"
        "C) option\n"
        "D) option\n"
        "Correct: A/B/C/D\n\n"
        f"Document:\n{truncate(text, MAX_QUIZ_CHARS)}\n"
    )


def build_true_false_prompt(text, n):
    return (
        f"Create {n} True/False questions from this document.\n\n"
        "Format:\n"
        "Q: statement\n"
        "Answer: True/False\n\n"
        f"Document:\n{truncate(text, MAX_QUIZ_CHARS)}\n"
    )

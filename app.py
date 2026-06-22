import streamlit as st
from google import genai

import fitz
import docx
import io
import os
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────────
# API KEY LOADER
# ─────────────────────────────
def load_api_key():
    return os.getenv("GEMINI_API_KEY", "")

# ─────────────────────────────
# INIT CLIENT
# ─────────────────────────────
def init_client(api_key):
    if not api_key:
        return None
    return genai.Client(api_key=api_key)

# ─────────────────────────────
# AUTO MODEL SELECTOR (NO ERRORS EVER)
# ─────────────────────────────
def get_model_name(client):
    try:
        models = client.models.list()

        priority = ["flash", "pro", "gemini"]

        for p in priority:
            for m in models:
                if p in m.name.lower():
                    return m.name

        return models[0].name if models else None

    except:
        return None

# ─────────────────────────────
# SAFE GEMINI CALL
# ─────────────────────────────
def call_model(client, prompt):
    try:
        model_name = get_model_name(client)

        if not model_name:
            return "❌ No Gemini model available"

        response = client.models.generate_content(
            model=model_name,
            contents=prompt
        )
        return response.text

    except Exception as e:
        return f"❌ Gemini Error: {str(e)}"

# ─────────────────────────────
# FILE EXTRACTION
# ─────────────────────────────
def extract_pdf(file_bytes):
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    return "\n".join(page.get_text() for page in doc)

def extract_docx(file_bytes):
    doc = docx.Document(io.BytesIO(file_bytes))
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())

def extract_image(file_bytes, client):
    image = Image.open(io.BytesIO(file_bytes))

    try:
        model = get_model_name(client)

        response = client.models.generate_content(
            model=model,
            contents=["Extract all text from this image clearly.", image]
        )
        return response.text
    except Exception as e:
        return f"❌ Image Error: {str(e)}"

# ─────────────────────────────
# AI FEATURES
# ─────────────────────────────

def ask_question(client, text, q):
    prompt = f"""
Answer ONLY from document:

{text[:12000]}

Question: {q}
"""
    return call_model(client, prompt)


def summarize(client, text):
    prompt = f"""
Summarize this document in simple words:

{text[:12000]}
"""
    return call_model(client, prompt)


def generate_mcqs(client, text, n):
    prompt = f"""
Create {n} multiple choice questions (MCQs) from this document.

Format:
Q: question
A) option
B) option
C) option
D) option
Correct: A/B/C/D

Document:
{text[:10000]}
"""
    return call_model(client, prompt)


def generate_true_false(client, text, n):
    prompt = f"""
Create {n} True/False questions from this document.

Format:
Q: statement
Answer: True/False

Document:
{text[:10000]}
"""
    return call_model(client, prompt)

# ─────────────────────────────
# STREAMLIT SETUP
# ─────────────────────────────
st.set_page_config(page_title="SmartDoc Analyzer", layout="wide")

if "doc_text" not in st.session_state:
    st.session_state.doc_text = ""

if "client" not in st.session_state:
    st.session_state.client = None

# ─────────────────────────────
# SIDEBAR
# ─────────────────────────────
with st.sidebar:
    st.title("🧠 SmartDoc")

    api_key = st.text_input(
        "Gemini API Key",
        value=load_api_key(),
        type="password"
    )

    if api_key:
        st.session_state.client = init_client(api_key)

        if st.session_state.client:
            st.success("Gemini Connected ✅")
        else:
            st.error("Invalid API Key")

    file = st.file_uploader(
        "Upload PDF / DOCX / Image",
        type=["pdf", "docx", "png", "jpg", "jpeg"]
    )

    if file and st.session_state.client:
        data = file.read()

        if file.name.endswith(".pdf"):
            text = extract_pdf(data)
        elif file.name.endswith(".docx"):
            text = extract_docx(data)
        else:
            text = extract_image(data, st.session_state.client)

        st.session_state.doc_text = text
        st.success("Document Loaded ✅")

# ─────────────────────────────
# MAIN UI
# ─────────────────────────────
st.title("🧠 SmartDoc Analyzer")

if not st.session_state.doc_text:
    st.info("Upload a document to start")
else:
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Q&A", "Summary", "MCQs", "True/False", "Quiz"
    ])

    # Q&A
    with tab1:
        q = st.text_input("Ask question")
        if q:
            st.write(ask_question(
                st.session_state.client,
                st.session_state.doc_text,
                q
            ))

    # SUMMARY
    with tab2:
        if st.button("Generate Summary"):
            st.write(summarize(
                st.session_state.client,
                st.session_state.doc_text
            ))

    # MCQS
    with tab3:
        n = st.slider("MCQs Count", 3, 15, 5)

        if st.button("Generate MCQs"):
            st.write(generate_mcqs(
                st.session_state.client,
                st.session_state.doc_text,
                n
            ))

    # TRUE / FALSE
    with tab4:
        n = st.slider("True/False Count", 3, 15, 5)

        if st.button("Generate True/False"):
            st.write(generate_true_false(
                st.session_state.client,
                st.session_state.doc_text,
                n
            ))

    # MIXED QUIZ
    with tab5:
        st.write("Full Quiz Generator")

        n = st.slider("Questions", 5, 20, 10)

        if st.button("Generate Full Quiz"):
            mcqs = generate_mcqs(st.session_state.client, st.session_state.doc_text, n//2)
            tf = generate_true_false(st.session_state.client, st.session_state.doc_text, n//2)

            st.subheader("📘 MCQs")
            st.write(mcqs)

            st.subheader("📗 True/False")
            st.write(tf)
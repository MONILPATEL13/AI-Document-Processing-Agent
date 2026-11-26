"""Web screen.  Usage: streamlit run app.py"""
import io
import json

import requests
import streamlit as st

from src.export import save_excel, to_tables
from src.llm import DEFAULT_MODEL
from src.pipeline import process_file

st.set_page_config(page_title="AI Document Processing Agent", layout="wide")
st.title("AI Document Processing Agent")
st.caption("Invoice PDF to JSON and Excel, using a local LLM through Ollama.")

model = st.sidebar.text_input("Ollama model", DEFAULT_MODEL)
uploads = st.file_uploader("Upload invoice PDFs", type="pdf",
                           accept_multiple_files=True)

if st.button("Extract data", disabled=not uploads):
    results = []
    progress = st.progress(0.0)
    for number, upload in enumerate(uploads, 1):
        with st.spinner(f"Reading {upload.name}"):
            try:
                results.append(process_file(upload.name, upload, model))
            except requests.RequestException as error:
                st.error(f"Could not use Ollama: {error}. Check that Ollama is "
                         f"running and run: ollama pull {model}")
                st.stop()
        progress.progress(number / len(uploads))
    st.session_state["results"] = results

if "results" in st.session_state:
    results = st.session_state["results"]
    invoices, items = to_tables(results)
    st.subheader("Invoices")
    st.dataframe(invoices)
    st.subheader("Line items")
    st.dataframe(items)

    buffer = io.BytesIO()
    save_excel(results, buffer)
    st.download_button("Download Excel report", buffer.getvalue(), "invoices.xlsx")
    st.download_button("Download JSON",
                       json.dumps(results, indent=2, ensure_ascii=False),
                       "invoices.json")

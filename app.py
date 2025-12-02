import streamlit as st
from ingest_pdf import extract_text_from_pdf
from splitter import split_into_clauses
from classifier_chain import analyze_clause
import json

st.title("PDF Legal Contract Analyzer MVP")

uploaded = st.file_uploader("Upload a text PDF", type=["pdf"])
if uploaded:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded.getbuffer())
    text = extract_text_from_pdf("temp.pdf")
    st.markdown("### Extracted text preview")
    st.text_area("text", text[:5000], height=200)

    if st.button("Analyze"):
        with st.spinner("Splitting into clauses..."):
            clauses = split_into_clauses(text)
        st.success(f"Found {len(clauses)} clause chunks")
        results = []
        for i, c in enumerate(clauses, 1):
            st.markdown(f"#### Clause {i}")
            st.write(c[:1000])
            with st.spinner("Analyzing clause with LLM..."):
                res = analyze_clause(c)
            st.json(res)
            results.append({"clause": c, **res})
        st.download_button("Download JSON report", data=json.dumps(results, indent=2), file_name="report.json", mime="application/json")

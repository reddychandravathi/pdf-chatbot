import streamlit as st
from PyPDF2 import PdfReader

st.set_page_config(page_title="PDF Chatbot")
st.title("📄 PDF Chatbot")

pdf = st.file_uploader("Upload a PDF", type="pdf")

if pdf:
    reader = PdfReader(pdf)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    st.success("PDF read successfully! Now ask your question.")
    question = st.text_input("What is your question?")

    if question:
        # Simple search
        lines = [l for l in text.split("\n") if question.lower() in l.lower()]
        if lines:
            st.write("**Answer:**")
            for l in lines[:5]:
                st.write("- " + l)
        else:
            st.write("Sorry, answer not found in this PDF. Try asking differently.")

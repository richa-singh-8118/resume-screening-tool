import streamlit as st
from resume_screening import match_resume
from PyPDF2 import PdfReader

def read_resume(file):
    if file.name.endswith(".txt"):
        return file.read().decode("utf-8")

    elif file.name.endswith(".pdf"):
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text

st.set_page_config(page_title="Resume Screening Tool", layout="centered")
st.title("📄 AI Resume Screening Tool")

job_desc = st.text_area("Paste Job Description")

uploaded_files = st.file_uploader(
    "Upload Resumes (.txt, .pdf)",
    type=["txt", "pdf"],
    accept_multiple_files=True
)

if st.button("Analyze"):
    if job_desc and uploaded_files:
        resumes = [read_resume(file) for file in uploaded_files]
        scores = match_resume(job_desc, resumes)

        st.subheader("📊 Matching Results")
        for file, score in zip(uploaded_files, scores):
            st.write(f"**{file.name}** → {round(score * 100, 2)}% match")
    else:
        st.warning("Please upload resumes and enter job description.")

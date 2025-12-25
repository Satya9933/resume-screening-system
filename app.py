
import streamlit as st
from resume_parser import extract_text_from_pdf
from ranking import rank_resumes

st.set_page_config(page_title="Resume Screening System", layout="centered")

st.title("📄 Intelligent Resume Screening System")
st.write("Upload resumes and job description to get ranked results")

job_description = st.text_area("📌 Paste Job Description")

uploaded_files = st.file_uploader(
    "📂 Upload Resumes (PDF)", 
    type="pdf", 
    accept_multiple_files=True
)

if st.button("🔍 Rank Resumes"):
    if job_description and uploaded_files:
        resumes_text = []
        for file in uploaded_files:
            resumes_text.append(extract_text_from_pdf(file))
        
        result = rank_resumes(resumes_text, job_description)
        st.success("✅ Ranking Completed")
        st.dataframe(result)
    else:
        st.error("❌ Please upload resumes and enter job description")

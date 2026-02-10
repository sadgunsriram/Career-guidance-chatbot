import streamlit as st
from pypdf import PdfReader

# Import your LangGraph backend
from agent import graph


# Page Config

st.set_page_config(
    page_title="AI Career Guidance Agent",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 AI Career Guidance Agent")
st.write("Upload your resume (PDF) or enter your profile text to get career guidance.")


# Helper Function: Read PDF
def extract_text_from_pdf(uploaded_file):
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


# User Inputs

st.subheader("📝 Enter Profile Details")

text_input = st.text_area(
    "Enter your education, skills, experience:",
    height=150,
    placeholder="Example: B.Tech CSE graduate with Python, ML, LangChain experience..."
)

st.subheader("📄 Upload Resume (PDF)")
pdf_file = st.file_uploader(
    "Upload your resume (optional)",
    type=["pdf"]
)

# Process Input

final_profile_text = ""

if text_input:
    final_profile_text += text_input + "\n"

if pdf_file:
    pdf_text = extract_text_from_pdf(pdf_file)
    print(f"PDF TEXT:\n{pdf_text}")
    final_profile_text += "\nResume Content:\n" + pdf_text


# Run Agent
if st.button("🚀 Get Career Recommendation"):
    if not final_profile_text.strip():
        st.warning("Please enter text or upload a PDF.")
    else:
        with st.spinner("Analyzing your profile..."):
            result = graph.invoke({
                "profile": final_profile_text
            })

        st.success("✅ Career Recommendation Ready!")
        st.markdown("### 🎯 Recommendation")
        st.write(result["recommendation"])

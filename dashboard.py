import streamlit as st
from Extracter import RecruitmentExtractor

# Create extractor object
extractor = RecruitmentExtractor()

# Page settings
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide"
)

# Title
st.title("🤖 AI Resume Analyzer")
st.write("Analyze a resume and extract languages, technologies, and skills.")

# Resume input
resume_text = st.text_area(
    "📄 Paste your resume here",
    height=250,
    placeholder="Paste the resume text here..."
)

# Analyze button
if st.button("🔍 Analyze Resume", use_container_width=True):

    if resume_text.strip() == "":
        st.warning("Please enter a resume first.")

    else:
        # Send resume to your extractor
        result = extractor.extract(resume_text)

        st.success("Resume analyzed successfully!")

        # Three columns
        col1, col2, col3 = st.columns(3)

        with col1:
            st.subheader("💻 Languages")
            st.write(result["Languages"])

        with col2:
            st.subheader("⚙️ Technologies")
            st.write(result["Technologies"])

        with col3:
            st.subheader("🧠 Skills")
            st.write(result["Skills"])
            
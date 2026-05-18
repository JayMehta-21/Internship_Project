import streamlit as st
from src.ui import apply_custom_ui


st.set_page_config(
    page_title="AI Resume Analyzer",
   
    layout="wide"
)


apply_custom_ui()


st.sidebar.title(" AI Resume Analyzer")
st.sidebar.markdown("Smart Recruitment Platform")

st.sidebar.markdown("---")

st.sidebar.info(
    "Analyze resumes, compare candidates, "
    "and support recruitment decisions."
)


st.title(" AI Resume–JD Matching Platform")

st.markdown("""
### Smart Candidate Screening & Recruitment Analytics

This platform helps recruiters:

✔ Analyze candidate resumes  
✔ Match skills with job requirements  
✔ Compare applicants  
✔ Generate recruitment insights  
✔ Support hiring decisions  
""")

st.markdown("---")


col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("""
    <div class="info-card">
    <h4> Resume Analysis</h4>
    <p>Automatically extract and analyze candidate skills and experience.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="info-card">
    <h4> Recruitment Dashboard</h4>
    <p>Visualize recruitment insights and candidate performance.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown("""
    <div class="info-card">
    <h4> Candidate Comparison</h4>
    <p>Compare candidates side-by-side for better hiring decisions.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")


st.subheader(" System Workflow")

st.markdown("""
1️⃣ Define Job Requirements  
2️⃣ Upload Candidate Resumes  
3️⃣ Extract Skills & Experience  
4️⃣ Match Candidates with Job Description  
5️⃣ Analyze Dashboard Insights  
6️⃣ Compare & Shortlist Candidates  
""")

st.markdown("---")

st.caption("Final Year Engineering Internship Project")
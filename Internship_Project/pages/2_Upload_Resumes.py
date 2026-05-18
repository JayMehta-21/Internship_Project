import streamlit as st
import pandas as pd
import zipfile
import tempfile
import os

from src.ui import apply_custom_ui
from src.pdf_reader import extract_text_from_pdf
from src.skill_extractor import (
    extract_skills,
    extract_experience_years
)

from src.matcher import (
    calculate_match,
    generate_summary
)


apply_custom_ui()


st.sidebar.title(" AI Resume Analyzer")
st.sidebar.markdown("Smart Recruitment Platform")


st.title(" Resume Processing Module")

st.markdown("""
Upload candidate resumes and analyze them
against job requirements.
""")

st.markdown("---")


if "jd_skills" not in st.session_state:

    st.warning(
        "Please configure Job Description first."
    )

else:


    jd_skills = st.session_state["jd_skills"]

    jd_experience = st.session_state[
        "jd_experience"
    ]



    st.subheader(" Upload Resumes")

    
    resume_files = st.file_uploader(
        " Upload Resume PDFs",
        type="pdf",
        accept_multiple_files=True
    )

    st.markdown("### OR")

    
    zip_file = st.file_uploader(
        " Upload ZIP Folder of Resumes",
        type="zip"
    )

    st.markdown("---")

    

    all_resumes = []

    
    if resume_files:

        all_resumes.extend(resume_files)

    

    if zip_file:

        with tempfile.TemporaryDirectory() as temp_dir:

            
            zip_path = os.path.join(
                temp_dir,
                zip_file.name
            )

            with open(zip_path, "wb") as f:

                f.write(zip_file.getbuffer())

            
            with zipfile.ZipFile(
                zip_path,
                "r"
            ) as zip_ref:

                zip_ref.extractall(temp_dir)


            for file_name in os.listdir(temp_dir):

                if file_name.endswith(".pdf"):

                    file_path = os.path.join(
                        temp_dir,
                        file_name
                    )

                    pdf_file = open(
                        file_path,
                        "rb"
                    )

                    all_resumes.append(pdf_file)


    if all_resumes:

        results = []

        with st.spinner(
            "Analyzing candidate resumes..."
        ):

            for resume in all_resumes:

                
                resume_text = extract_text_from_pdf(
                    resume
                )

                
                resume_skills = extract_skills(
                    resume_text
                )

                
                experience_found = (
                    extract_experience_years(
                        resume_text
                    )
                )

                
                score, matched, missing = (
                    calculate_match(
                        jd_skills,
                        resume_skills
                    )
                )

                
                if (
                    experience_found >=
                    jd_experience
                ):

                    score += 5

                else:

                    score -= 5

                score = max(
                    0,
                    min(score, 100)
                )

                
                summary = generate_summary(
                    matched,
                    missing
                )

                

                if score >= 80:

                    decision = (
                        "Highly Recommended"
                    )

                elif score >= 60:

                    decision = "Recommended"

                else:

                    decision = (
                        "Not Recommended"
                    )

                

                resume_name = getattr(
                    resume,
                    "name",
                    "Uploaded Resume"
                )

                results.append({

                    "Resume Name":
                    resume_name,

                    "Score":
                    round(score, 2),

                    "Experience":
                    experience_found,

                    "Matched":
                    ", ".join(matched),

                    "Missing":
                    ", ".join(missing),

                    "Summary":
                    summary,

                    "Decision":
                    decision
                })

        

        df = pd.DataFrame(results)

        
        df = df.sort_values(
            by="Score",
            ascending=False
        ).reset_index(drop=True)

        
        df["Rank"] = df.index + 1

        
        st.session_state["results"] = df

        

        try:

            old_history = pd.read_csv(
                "history.csv"
            )

            updated_history = pd.concat(

                [old_history, df],

                ignore_index=True
            )

        except:

            updated_history = df

        updated_history.to_csv(
            "history.csv",
            index=False
        )


        st.success(
            "Resume analysis completed successfully!"
        )

        st.markdown("---")

        

        st.subheader(" Quick Insights")

        col1, col2, col3 = st.columns(3)

        
        with col1:

            st.markdown(f"""
            <div class="metric-card">
            <h4>Total Resumes</h4>
            <h2>{len(df)}</h2>
            </div>
            """, unsafe_allow_html=True)

        
        with col2:

            st.markdown(f"""
            <div class="metric-card">
            <h4>Top Score</h4>
            <h2>{df['Score'].max()}</h2>
            </div>
            """, unsafe_allow_html=True)

        
        with col3:

            st.markdown(f"""
            <div class="metric-card">
            <h4>Average Score</h4>
            <h2>{round(df['Score'].mean(), 2)}</h2>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # ==================================================
        # PREVIEW TABLE
        # ==================================================

        st.subheader(" Candidate Preview")

        st.dataframe(df)


st.caption(
    "Resume Screening & Processing Module"
)
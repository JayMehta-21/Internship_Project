import streamlit as st

from src.ui import apply_custom_ui

apply_custom_ui()


st.sidebar.title(" AI Resume Analyzer")
st.sidebar.markdown("Smart Recruitment Platform")

st.title(" Job Description Configuration")

st.markdown("""
Configure recruitment requirements for 
candidate screening and analysis.
""")

st.markdown("---")

st.subheader(" Job Information")

col1, col2 = st.columns(2)

with col1:

    job_role = st.text_input(
        "Job Role",
        placeholder="Example: Python Developer"
    )

with col2:

    job_type = st.selectbox(

        "Job Type",

        [
            "Internship",
            "Full-Time",
            "Part-Time",
            "Remote"
        ]
    )

st.markdown("---")

st.subheader(" Skill Requirements")

SKILLS_LIST = [

    "python",
    "java",
    "c",
    "c++",
    "javascript",

    "html",
    "css",
    "react",
    "angular",
    "node js",

    "django",
    "flask",

    "sql",
    "mysql",
    "postgresql",
    "mongodb",

    "excel",
    "power bi",
    "tableau",

    "machine learning",
    "deep learning",
    "data analysis",

    "pandas",
    "numpy"
]

col1, col2 = st.columns(2)

with col1:

    required_skills = st.multiselect(

        "Required Skills",

        SKILLS_LIST
    )

with col2:

    preferred_skills = st.multiselect(

        "Preferred Skills",

        SKILLS_LIST
    )

st.markdown("---")

st.subheader(" Experience & Qualification")

col1, col2 = st.columns(2)

with col1:

    required_experience = st.number_input(

        "Minimum Experience (Years)",

        min_value=0,

        max_value=20,

        value=1
    )

with col2:

    education = st.selectbox(

        "Required Qualification",

        [
            "Any",
            "B.Tech",
            "BCA",
            "MCA",
            "B.Sc",
            "MBA"
        ]
    )

st.markdown("---")

st.subheader(" Screening Settings")

col1, col2 = st.columns(2)

with col1:

    minimum_score = st.slider(

        "Minimum Match Score",

        min_value=0,

        max_value=100,

        value=60
    )

with col2:

    shortlist_count = st.number_input(

        "Candidates to Shortlist",

        min_value=1,

        max_value=20,

        value=3
    )

st.markdown("---")

if st.button(" Save Job Description"):

    # Store in Session State
    st.session_state["job_role"] = job_role

    st.session_state["job_type"] = job_type

    st.session_state["jd_skills"] = required_skills

    st.session_state[
        "preferred_skills"
    ] = preferred_skills

    st.session_state[
        "jd_experience"
    ] = required_experience

    st.session_state[
        "education"
    ] = education

    st.session_state[
        "minimum_score"
    ] = minimum_score

    st.session_state[
        "shortlist_count"
    ] = shortlist_count

    # Success Message
    st.success(
        "Job description saved successfully!"
    )

    st.markdown("---")


    st.subheader(" Job Summary")

    st.info(
        f"""
        Job Role: {job_role}

        Job Type: {job_type}

        Required Skills: {len(required_skills)}

        Preferred Skills: {len(preferred_skills)}

        Minimum Experience: {required_experience} Years

        Qualification: {education}

        Minimum Match Score: {minimum_score}

        Shortlist Count: {shortlist_count}
        """
    )


st.caption(
    "Recruitment Configuration & Screening Module"
)
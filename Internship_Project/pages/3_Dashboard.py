import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
from collections import Counter

from src.ui import apply_custom_ui


apply_custom_ui()

st.sidebar.title(" AI Resume Analyzer")
st.sidebar.markdown("Smart Recruitment Platform")

st.title(" Recruitment Analytics Dashboard")

st.markdown("""
Visualize candidate insights, recruitment trends,
and hiring recommendations.
""")

st.markdown("---")


if "results" not in st.session_state:

    st.warning(
        "No candidate data available. "
        "Please upload resumes first."
    )

else:

    
    df = st.session_state["results"]


    st.subheader(" Recruitment Overview")

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.markdown("""
        <div class="metric-card">
            <h4>Total Resumes</h4>
            <h2>{}</h2>
        </div>
        """.format(len(df)), unsafe_allow_html=True)

    
    with col2:

        top_score = round(df["Score"].max(), 2)

        st.markdown(f"""
        <div class="metric-card">
            <h4>Top Score</h4>
            <h2>{top_score}</h2>
        </div>
        """, unsafe_allow_html=True)

    
    with col3:

        avg_score = round(df["Score"].mean(), 2)

        st.markdown(f"""
        <div class="metric-card">
            <h4>Average Score</h4>
            <h2>{avg_score}</h2>
        </div>
        """, unsafe_allow_html=True)

    
    with col4:

        recommended = len(df[df["Score"] >= 60])

        st.markdown(f"""
        <div class="metric-card">
            <h4>Recommended</h4>
            <h2>{recommended}</h2>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")



    top_candidate = df.iloc[0]

    st.subheader(" Top Candidate Insight")

    st.markdown(f"""
    <div class="info-card">

    <h3>{top_candidate['Resume Name']}</h3>

    <p>
    This candidate achieved the highest matching score
    based on skills and experience analysis.
    </p>

    <ul>
        <li><b>Score:</b> {top_candidate['Score']}%</li>
        <li><b>Experience:</b> {top_candidate['Experience']} Years</li>
        <li><b>Decision:</b> {top_candidate['Decision']}</li>
    </ul>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    

    col1, col2 = st.columns(2)


    with col1:

        st.subheader(" Candidate Status")

        status_count = df["Decision"].value_counts()

        fig1, ax1 = plt.subplots()

        ax1.pie(
            status_count,
            labels=status_count.index,
            autopct='%1.1f%%'
        )

        ax1.set_title("Recommendation Distribution")

        st.pyplot(fig1)

    
    with col2:

        st.subheader(" Candidate Strength")

        def strength(score):

            if score >= 80:
                return "Strong"

            elif score >= 60:
                return "Moderate"

            else:
                return "Weak"

        df["Strength"] = df["Score"].apply(strength)

        strength_count = df["Strength"].value_counts()

        fig2, ax2 = plt.subplots()

        ax2.bar(
            strength_count.index,
            strength_count.values
        )

        ax2.set_title("Candidate Strength Levels")

        st.pyplot(fig2)

    st.markdown("---")



    st.subheader(" Candidate Score Distribution")

    chart_data = df.set_index(
        "Resume Name"
    )["Score"]

    st.bar_chart(chart_data)

    st.markdown("---")

    

    col1, col2 = st.columns(2)

    
    with col1:

        st.subheader(" Top Matched Skills")

        all_skills = []

        for skills in df["Matched"]:

            if skills:

                all_skills.extend(
                    skills.split(", ")
                )

        top_skills = Counter(
            all_skills
        ).most_common(5)

        for skill, count in top_skills:

            st.success(
                f"{skill} → {count} candidates"
            )

    
    with col2:

        st.subheader(" Missing Skills")

        missing_skills = []

        for skills in df["Missing"]:

            if skills:

                missing_skills.extend(
                    skills.split(", ")
                )

        missing = Counter(
            missing_skills
        ).most_common(5)

        for skill, count in missing:

            st.error(
                f"{skill} → Missing in {count} resumes"
            )

    st.markdown("---")


    st.subheader(" Experience Analysis")

    col1, col2 = st.columns(2)

    
    with col1:

        highest_exp = df["Experience"].max()

        st.info(
            f"Highest Experience: "
            f"{highest_exp} Years"
        )

    
    with col2:

        average_exp = round(
            df["Experience"].mean(),
            2
        )

        st.info(
            f"Average Experience: "
            f"{average_exp} Years"
        )

    
    st.markdown("### Experienced Candidates")

    experienced = df[
        df["Experience"] >= average_exp
    ]

    st.table(
        experienced[
            ["Resume Name", "Experience"]
        ]
    )

    st.markdown("---")


    st.subheader(" Recruitment Recommendation")

    shortlist = df[df["Score"] >= 60]

    if len(shortlist) > 0:

        st.success(
            f"{len(shortlist)} candidates are "
            f"recommended for the next recruitment round."
        )

    else:

        st.warning(
            "No strong candidates found "
            "for shortlisting."
        )


st.caption(
    "Recruitment Analytics & Decision Support Dashboard"
)
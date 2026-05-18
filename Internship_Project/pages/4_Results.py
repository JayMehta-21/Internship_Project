import streamlit as st
import pandas as pd

from src.ui import apply_custom_ui


apply_custom_ui()


st.sidebar.title(" AI Resume Analyzer")
st.sidebar.markdown("Smart Recruitment Platform")


st.title(" Candidate Results")

st.markdown("""
Analyze candidate performance, 
compare applicants, and support recruitment decisions.
""")

st.markdown("---")


if "results" not in st.session_state:

    st.warning(
        "No candidate results found. "
        "Please upload resumes first."
    )

else:

    
    df = st.session_state["results"]


    top = df.iloc[0]

    st.markdown("""
    <div class="info-card">
    <h2> Top Candidate</h2>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        st.success(
            f"{top['Resume Name']}"
        )

        st.write(
            f"Score: {top['Score']}%"
        )

        st.write(
            f"Experience: {top['Experience']} Years"
        )

    with col2:

        st.info(
            "This candidate achieved the highest "
            "matching score based on skills "
            "and experience."
        )

    st.markdown("---")


    st.subheader(" Candidate Summary Table")

    st.dataframe(df)

    st.markdown("---")


    st.subheader(" Detailed Candidate Analysis")

    for i, row in df.iterrows():

        with st.container():

            st.markdown(f"""
            <div class="info-card">
            <h4> {row['Resume Name']}</h4>
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:

                st.write(
                    f"**Score:** {row['Score']}%"
                )

                st.write(
                    f"**Experience:** "
                    f"{row['Experience']} Years"
                )

                st.write(
                    f"**Decision:** "
                    f"{row['Decision']}"
                )

            with col2:

                st.write(
                    f"**Matched Skills:** "
                    f"{row['Matched']}"
                )

                st.write(
                    f"**Missing Skills:** "
                    f"{row['Missing']}"
                )

            st.write(
                f"**Summary:** "
                f"{row['Summary']}"
            )

            st.markdown("---")


    st.subheader(" Candidate Comparison")

    candidate_names = df["Resume Name"].tolist()

    col1, col2 = st.columns(2)

    with col1:

        candidate1 = st.selectbox(
            "Select Candidate 1",
            candidate_names
        )

    with col2:

        candidate2 = st.selectbox(
            "Select Candidate 2",
            candidate_names,
            index=1 if len(candidate_names) > 1 else 0
        )

    cand1 = df[
        df["Resume Name"] == candidate1
    ].iloc[0]

    cand2 = df[
        df["Resume Name"] == candidate2
    ].iloc[0]

    comparison_data = {

        "Feature": [

            "Score",
            "Experience",
            "Decision",
            "Matched Skills",
            "Missing Skills"
        ],

        candidate1: [

            str(cand1["Score"]),
            str(cand1["Experience"]),
            str(cand1["Decision"]),
            str(cand1["Matched"]),
            str(cand1["Missing"])
        ],

        candidate2: [

            str(cand2["Score"]),
            str(cand2["Experience"]),
            str(cand2["Decision"]),
            str(cand2["Matched"]),
            str(cand2["Missing"])
        ]
    }

    comparison_df = pd.DataFrame(
        comparison_data
    )

    st.table(comparison_df)

    st.markdown("---")


    st.subheader(" Download Results")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(

        label="Download Candidate Results",

        data=csv,

        file_name="candidate_results.csv",

        mime="text/csv"
    )

st.caption("Candidate Analysis & Decision Module")
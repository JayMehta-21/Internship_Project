import streamlit as st

def apply_custom_ui():

    st.markdown("""
    <style>

    /* Main App Background */
    .stApp {
        background-color: #0f172a;
        color: white;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #111827;
    }

    section[data-testid="stSidebar"] * {
        color: white;
    }

    /* Headings */
    h1, h2, h3, h4 {
        color: white;
    }

    /* Metric Cards */
    .metric-card {
        background: linear-gradient(
            135deg,
            #1e293b,
            #334155
        );

        padding: 20px;

        border-radius: 15px;

        border: 1px solid #475569;

        text-align: center;

        margin-bottom: 15px;

        color: white;
    }

    /* Info Cards */
    .info-card {

        background: linear-gradient(
            135deg,
            #1e293b,
            #0f172a
        );

        padding: 20px;

        border-radius: 15px;

        border: 1px solid #334155;

        margin-bottom: 15px;

        color: white;
    }

    /* Buttons */
    .stButton > button {

        background-color: #2563eb;

        color: white;

        border-radius: 10px;

        height: 45px;

        border: none;

        width: 100%;

        font-weight: 600;
    }

    /* Dataframe */
    .stDataFrame {

        border-radius: 10px;
    }

    /* Hide Streamlit Footer */
    footer {
        visibility: hidden;
    }

    /* Better spacing */
    .block-container {
        padding-top: 2rem;
    }

    </style>
    """, unsafe_allow_html=True)
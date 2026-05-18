import streamlit as st
import pandas as pd
import os


st.title(" Candidate History")


if os.path.exists("history.csv"):

    
    history = pd.read_csv("history.csv")

    st.subheader(" Previous Candidate Records")

    st.dataframe(history)

    st.markdown("---")

    
    csv = history.to_csv(index=False).encode("utf-8")

    st.download_button(
        label=" Download History",
        data=csv,
        file_name="candidate_history.csv",
        mime="text/csv"
    )

    st.markdown("---")

    
    if st.button(" Delete History"):

        os.remove("history.csv")

        st.success("History deleted successfully.")

else:

    st.info("No history available yet.")
import streamlit as st

pages = [
    st.Page("pages/01_Genre_Predictor.py", title="Genre Predictor", icon="🎸"),
    st.Page("pages/02_Decade_Predictor.py", title="Decade Predictor", icon="🕰️"),
]

st.navigation(pages).run()

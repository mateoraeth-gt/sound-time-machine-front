import streamlit as st
import requests

st.set_page_config(
    page_title="Home Page",
    page_icon="🎸🎵",
    menu_items={
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# This is a header. This is an *extremely* cool app!"
    }
)

"""
## Welcome to the Sound Time Machine !
"""

st.markdown(
    """
#### We aim to predict the genre and decade of any sound sample you provide us:
"""
)

st.image('images/visual_home.webp')

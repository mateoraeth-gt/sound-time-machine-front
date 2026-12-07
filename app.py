import streamlit as st
import requests

"""
# Sound Time Machine
"""

st.markdown(
    """
#### Drag and drop your mp3 file to discover its music genre:
"""
)

uploaded_file = st.file_uploader(
    "Drag and drop an MP3 here",
    type=["mp3"],
)

if st.button('Prediction'):
    # print is visible in the server output, not in the page

    st.write('I was clicked 🎉')

    url = f"{st.secrets['API_URL']}/predict"

    response = requests.get(url).json()
    st.json(response)

    st.write('Your song genre', response)

else:
    st.write('I was not clicked 😞')

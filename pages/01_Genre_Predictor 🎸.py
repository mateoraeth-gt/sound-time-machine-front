import streamlit as st
import requests

"""
# Sound Time Machine - Genre Predictor 🎵🎵🎵
"""

st.markdown(
    """
#### Let's guess your audio file genre:
"""
)

mp3_file = st.file_uploader(
    "Drag and drop an MP3 here",
    type=["mp3"],
)

st.audio(
    mp3_file,
    format="audio/mpeg",
    loop=True,
    alt="sample",
)

if st.button('Prediction'):
    # print is visible in the server output, not in the page
    st.write('I was clicked 🎉')

    url = f"{st.secrets['API_URL']}/predict_from_mp3_files"
    response = requests.post(
        url,
        files={"mp3": mp3_file}
    )

    scores = response.json()

    st.write("Code :", response.status_code)
    st.write('Your song genre', scores)
    st.bar_chart(scores)

else:
    st.write('I was not clicked 😞')

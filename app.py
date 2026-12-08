import streamlit as st
import requests

"""
# Sound Time Machine Test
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

st.audio(
    uploaded_file,
    format="audio/mpeg",
    loop=True,
    alt="A cat purring contentedly",
)

if st.button('Prediction'):
    # print is visible in the server output, not in the page
    st.write('I was clicked 🎉')

    url = f"{st.secrets['API_URL']}/predict_from_mp3_files"
    response = requests.post(
        url,
        files={"mp3": (uploaded_file.name, uploaded_file.getvalue(), "audio/mpeg")},
        timeout=180,
    )

    scores = response.json()

    st.write("Code :", response.status_code)
    st.write('Your song genre', scores)
    st.bar_chart(scores)

else:
    st.write('I was not clicked 😞')

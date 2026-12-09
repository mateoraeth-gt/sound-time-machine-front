import streamlit as st
import requests
import streamlit as st
import requests
import librosa
import numpy as np
import io
from pathlib import Path
import math
import matplotlib.pyplot as plt
import pandas as pd


st.set_page_config(
    page_title="Genre Predictor",
    page_icon="🎸🎵",
    menu_items={
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# This is a header. This is an *extremely* cool app!"
    }
)

st.title("Welcome to the Sound Time Machine 🎵")

st.markdown("""
    ### Let's predict the genre !
""")

mp3_files = st.file_uploader(
    "Drag and drop up to 6 MP3 files:", type=["mp3"], accept_multiple_files=True
)
if not mp3_files:
    st.stop()

if len(mp3_files) > 6:
    st.warning("Please upload 6 files maximum.")
    st.stop()

st.markdown("""
    ### Audio of the first sample:
""")

st.audio(mp3_files[0])

# Génération du spectrogramme du premier cut

st.markdown("""
    ### Spectogram of the first sample:
""")

signal, sr = librosa.load(mp3_files[0], sr=None)
mel_spec = librosa.feature.melspectrogram(y=signal, sr=sr, hop_length=512, fmax=8000)
mel_spec_db = librosa.power_to_db(mel_spec, ref=np.max)

fig, ax = plt.subplots(figsize=(10, 4))
img = librosa.display.specshow(
    mel_spec_db, sr=sr, hop_length=512,
    x_axis="time", y_axis="mel", fmax=8000, ax=ax,
)
fig.colorbar(img, ax=ax, format="%+2.0f dB")
ax.set_title("Mel spectrogram")
st.pyplot(fig)

st.markdown("""
    ### Let's predict:
""")

if st.button("Predict"):
    samples = [("samples", (sample.name, sample.getvalue())) for sample in mp3_files]
    response = requests.post(f"{st.secrets['API_URL']}/predict/genre", files=samples)

    if not response.ok:
        st.error(f"API error {response.status_code}: {response.json()}")
        st.stop()

    scores = response.json()
    st.success(f"Your song genre: **{max(scores, key=scores.get)}**")
    st.bar_chart(scores)

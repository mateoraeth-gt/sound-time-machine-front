import streamlit as st
import requests
import librosa
import numpy as np
import io
from pathlib import Path
import math
import matplotlib.pyplot as plt
import pandas as pd


"""
# Sound Time Machine - Decade Predictor 🎵🎵🎵
"""


st.markdown(
    """
#### Drag and drop your mp3 file to discover its decade:
"""
)

mp3_file = st.file_uploader(
    "Drag and drop an MP3 here",
    type=["mp3"],
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

if mp3_file is None:
    st.info("Upload an MP3 file to get started.")
    st.stop()   # le script s'arrête ici tant qu'aucun fichier n'est déposé

# écrit le MP3 sur le disque
mp3_path = UPLOAD_DIR / mp3_file.name
mp3_path.write_bytes(mp3_file.getvalue())

# Lecteur Audio intégré

st.audio(
    mp3_file,
    format="audio/mpeg",
    loop=True,
    alt="A cat purring contentedly",
)

# Génération du spectrogramme

if mp3_file is None:
    st.info("Upload an MP3 file to get started.")
    st.stop()   # arrête le script ici tant qu'aucun fichier n'est déposé

# Spectrogramme
signal, sr = librosa.load(mp3_path, sr=None)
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

### Bloc de prédiction

if st.button('Prediction'):
    # print is visible in the server output, not in the page
    st.write('I was clicked 🎉')

    url = f"{st.secrets['API_URL']}/predict_decade_from_mp3_files"
    response = requests.post(
        url,
        files={"mp3": mp3_file}
    )

# Most close decade

    scores = response.json()
    best = max(scores, key=scores.get)   # la clé avec la plus grande probabilité
    st.success(f"Your song decade: {best} ({scores[best]:.0%})")

# Result per decade in a dataframe shape

    df = pd.DataFrame(scores.items(), columns=["Decade", "Probability"])
    df = df.sort_values("Probability", ascending=False).reset_index(drop=True)

    st.write('Your song decade compatibility :')
    st.dataframe(df, column_config={
        "Probability": st.column_config.ProgressColumn(
            "Probability", format="%1.2f%%", min_value=0, max_value=100)
        }
                 )

else:
    st.write('I was not clicked 😞')

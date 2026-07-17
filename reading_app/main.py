from pathlib import Path

import streamlit as st
from PIL import Image

# Import as a package (reading_app.helper) so it never clashes with the
# identically named helper inside detection_app when both run in one process.
from reading_app.helper import detect_plate

# --- Title ---
st.title("Plate Reading System 🚗")

# --- Upload ---
st.header("Upload an Image")
file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

# --- Model path (relative to THIS file, not the current working directory) ---
# Path(__file__) -> reading_app/main.py
# .parent        -> reading_app/
MODEL_PATH = Path(__file__).parent / "models" / "okuma_best.pt"

# --- Inference ---
if file is not None:
    st.header("Original Image")
    image = Image.open(file).convert("RGB")
    st.image(image, use_container_width=True)

    st.header("Detection Result")
    detection_result = detect_plate(image, str(MODEL_PATH))
    st.image(detection_result, use_container_width=True)

from pathlib import Path

import streamlit as st
from PIL import Image

# Import as a package (detection_app.helper) so it never clashes with the
# identically named helper inside reading_app when both run in one process.
from detection_app.helper import detect_plate

# --- Title ---
st.title("Plate Recognition System 🚗")

# --- Upload ---
st.header("Upload an Image")
file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

# --- Model path (relative to THIS file, not the current working directory) ---
# Path(__file__) -> detection_app/main.py
# .parent        -> detection_app/
MODEL_PATH = Path(__file__).parent / "models" / "tespit_best.pt"

# --- Inference ---
if file is not None:
    st.header("Original Image")
    image = Image.open(file).convert("RGB")
    st.image(image, use_container_width=True)

    st.header("Detection Result")
    detection_result, crop_img, is_detected = detect_plate(image, str(MODEL_PATH))

    if is_detected != 0:
        st.write("#### [INFO] Detection Result", is_detected)
        st.image(crop_img, use_container_width=True)
    else:
        st.write("#### [INFO] No Plate Detected!")
        st.image(detection_result, use_container_width=True)

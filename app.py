"""
PLATE-APP — Main entry point (Streamlit multipage).

Runs the whole project from the repository root:

    streamlit run app.py

The sidebar lets you switch between the two apps:
  * Plate Detection  -> detection_app/main.py
  * Plate Reading    -> reading_app/main.py

Uses the modern st.navigation / st.Page API (Streamlit >= 1.36).
"""

import streamlit as st

# Global page config — set ONCE here, at the top level of the app.
st.set_page_config(
    page_title="Plate App",
    page_icon="🚗",
    layout="centered",
)


def home() -> None:
    """Landing page shown when the app first loads."""
    st.title("License Plate Toolkit 🚗")
    st.markdown(
        """
        Welcome! This app bundles two YOLO-powered tools:

        - **🔍 Plate Detection** — locate the license plate in an image and crop it.
        - **🔤 Plate Reading** — read/annotate the characters on a plate.

        Use the **sidebar on the left** to pick a tool and upload an image.
        """
    )
    st.info("Select a page from the sidebar to get started.", icon="👈")


# Define the pages. st.Page can point directly at the existing scripts.
home_page = st.Page(home, title="Home", icon="🏠", default=True)
# Both scripts are named main.py, so we set an explicit, unique url_path on
# each page — otherwise Streamlit infers the same pathname ("main") for both
# and raises "URL pathnames must be unique".
detection_page = st.Page(
    "detection_app/main.py",
    title="Plate Detection",
    icon="🔍",
    url_path="detection",
)
reading_page = st.Page(
    "reading_app/main.py",
    title="Plate Reading",
    icon="🔤",
    url_path="reading",
)

# Build the sidebar navigation and run the selected page.
pg = st.navigation(
    {
        "Home": [home_page],
        "Applications": [detection_page, reading_page],
    }
)
pg.run()

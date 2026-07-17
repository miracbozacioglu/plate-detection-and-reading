# License Plate Toolkit 🚗

A Streamlit web app that bundles two YOLO-powered computer-vision tools for
vehicle license plates:

- **🔍 Plate Detection** — locates the license plate in an uploaded image, draws
  the bounding box, and returns a cropped image of the plate.
- **🔤 Plate Reading** — detects and annotates the characters on a plate.

Both tools run [Ultralytics YOLO](https://github.com/ultralytics/ultralytics)
models and share a single multipage Streamlit interface with sidebar
navigation.

---

## 🖼️ Demo

Upload a `.jpg`, `.jpeg`, or `.png` image, and the app returns the annotated
result. Switch between the two tools using the sidebar.

---

## 📁 Project Structure

```
PLATE-APP/
├── app.py                     # Main entry point (multipage navigation)
├── requirements.txt           # Python dependencies
├── .gitignore
├── README.md
│
├── detection_app/
│   ├── __init__.py
│   ├── main.py                # "Plate Detection" page
│   ├── helper.py              # detect_plate() — detection + crop
│   └── models/
│       └── tespit_best.pt     # YOLO detection weights
│
└── reading_app/
    ├── __init__.py
    ├── main.py                # "Plate Reading" page
    ├── helper.py              # detect_plate() — character annotation
    └── models/
        └── okuma_best.pt      # YOLO reading weights
```

---

## 🚀 Getting Started (Local)

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/plate-app.git
cd plate-app
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

Always run from the **repository root** so the page paths resolve correctly:

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## ☁️ Deployment

### Streamlit Community Cloud
1. Push this repository to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app**.
3. Select the repo/branch and set **Main file path** to `app.py`.
4. Deploy.

### Hugging Face Spaces
1. Create a new Space with the **Streamlit** SDK.
2. Push this repository to the Space.
3. Ensure the entry file is `app.py`.

> **⚠️ Model weights:** The app needs the `.pt` files at runtime. They are only
> ~6 MB each, so the simplest approach is to **commit them to the repo**
> (already allowed in `.gitignore`). If you prefer to keep weights out of Git,
> use [Git LFS](https://git-lfs.com/) or download them at startup — otherwise
> the deployed app will fail to load its models.

---

## 🛠️ Tech Stack

- [Streamlit](https://streamlit.io/) — web UI
- [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) — object detection
- [OpenCV (headless)](https://pypi.org/project/opencv-python-headless/) — image processing
- [NumPy](https://numpy.org/) / [Pillow](https://python-pillow.org/)

---

## 📄 License

Add your license here (e.g. MIT).

<div align="center">

# 🚗 License Plate Toolkit

### Two YOLO-powered computer-vision tools for vehicle license plates, in one Streamlit app.

<p>
  <img alt="Python"    src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-1.36+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img alt="YOLO"      src="https://img.shields.io/badge/Ultralytics-YOLO-0B23A9?style=for-the-badge&logo=yolo&logoColor=white">
  <img alt="OpenCV"    src="https://img.shields.io/badge/OpenCV-headless-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white">
</p>

<p>
  <img alt="License" src="https://img.shields.io/badge/License-MIT-green?style=flat-square">
  <img alt="Status"  src="https://img.shields.io/badge/status-active-success?style=flat-square">
  <img alt="PRs"     src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square">
</p>

</div>

<hr>

<table>
<tr>
<td width="50%" valign="top">

### 🔍 Plate Detection
Locates the license plate in an uploaded image, draws the bounding box, and returns a **cropped** image of the plate.

</td>
<td width="50%" valign="top">

### 🔤 Plate Reading
Detects and **annotates the characters** on a plate, drawing labeled boxes over each recognized region.

</td>
</tr>
</table>

Both tools run <a href="https://github.com/ultralytics/ultralytics">Ultralytics YOLO</a> models behind a single multipage Streamlit interface with sidebar navigation.

<hr>

## 📑 Table of Contents

<p>
  <a href="#-demo">Demo</a> &nbsp;•&nbsp;
  <a href="#-project-structure">Structure</a> &nbsp;•&nbsp;
  <a href="#-getting-started-local">Getting Started</a> &nbsp;•&nbsp;
  <a href="#%EF%B8%8F-deployment">Deployment</a> &nbsp;•&nbsp;
  <a href="#%EF%B8%8F-tech-stack">Tech Stack</a> &nbsp;•&nbsp;
  <a href="#-license">License</a>
</p>

<hr>

## 🖼️ Demo

<div align="center">

<em>Upload a <code>.jpg</code>, <code>.jpeg</code>, or <code>.png</code> and get the annotated result.<br>Switch between the two tools using the sidebar.</em>

<br><br>

<!-- 👇 Replace with a real screenshot / GIF once deployed -->
<img src="https://via.placeholder.com/720x360.png?text=Add+a+screenshot+or+GIF+here" alt="App demo" width="720">

</div>

<hr>

## 📁 Project Structure

```text
PLATE-APP/
├── app.py                     # 🚪 Main entry point (multipage navigation)
├── requirements.txt           # 📦 Python dependencies
├── .gitignore
├── README.md
│
├── detection_app/
│   ├── __init__.py
│   ├── main.py                # "Plate Detection" page
│   ├── helper.py              # detect_plate() — detection + crop
│   └── models/
│       └── tespit_best.pt     # 🧠 YOLO detection weights
│
└── reading_app/
    ├── __init__.py
    ├── main.py                # "Plate Reading" page
    ├── helper.py              # detect_plate() — character annotation
    └── models/
        └── okuma_best.pt      # 🧠 YOLO reading weights
```

<hr>

## 🚀 Getting Started (Local)

<details open>
<summary><b>Step-by-step setup</b></summary>

<br>

**1. Clone the repository**

```bash
git clone https://github.com/<your-username>/plate-app.git
cd plate-app
```

**2. Create a virtual environment** <em>(recommended)</em>

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the app** — always from the **repository root**:

```bash
streamlit run app.py
```

The app opens at <kbd>http://localhost:8501</kbd>.

</details>

<hr>

## ☁️ Deployment

<table>
<tr>
<th align="left">☁️ Streamlit Community Cloud</th>
<th align="left">🤗 Hugging Face Spaces</th>
</tr>
<tr>
<td valign="top">

1. Push this repo to GitHub.
2. Open <a href="https://share.streamlit.io">share.streamlit.io</a> → **New app**.
3. Set **Main file path** to <code>app.py</code>.
4. Click **Deploy**.

</td>
<td valign="top">

1. Create a new Space with the **Streamlit** SDK.
2. Push this repo to the Space.
3. Ensure the entry file is <code>app.py</code>.

</td>
</tr>
</table>

> [!WARNING]
> **Model weights are required at runtime.** The `.pt` files are only ~6 MB each,
> so the simplest approach is to **commit them** (already allowed in `.gitignore`).
> If you'd rather keep weights out of Git, use <a href="https://git-lfs.com/">Git LFS</a>
> or download them at startup — otherwise the deployed app will fail to load its models.

<hr>

## 🛠️ Tech Stack

<div align="center">

| Layer | Technology |
|:---:|:---|
| 🖥️ **UI** | [Streamlit](https://streamlit.io/) |
| 🧠 **Model** | [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) |
| 🎨 **Image Processing** | [OpenCV (headless)](https://pypi.org/project/opencv-python-headless/) |
| 🔢 **Arrays / Images** | [NumPy](https://numpy.org/) · [Pillow](https://python-pillow.org/) |

</div>

<hr>

## 📄 License

<p align="center">
Distributed under the <b>MIT License</b>. See <code>LICENSE</code> for details.
</p>

<div align="center">
<sub>Built with ❤️ using Streamlit &amp; YOLO</sub>
</div>

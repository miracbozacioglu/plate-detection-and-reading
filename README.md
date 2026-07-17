<div align="center">

# 🚗 Plaka Tanıma Sistemi

### Araç plakaları için YOLO tabanlı iki bilgisayarlı görü aracı, tek bir Streamlit uygulamasında.

<p>
  <img alt="Python"    src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-1.36+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img alt="YOLO"      src="https://img.shields.io/badge/Ultralytics-YOLO-0B23A9?style=for-the-badge&logo=yolo&logoColor=white">
  <img alt="OpenCV"    src="https://img.shields.io/badge/OpenCV-headless-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white">
</p>

<p>
  <img alt="License" src="https://img.shields.io/badge/Lisans-MIT-green?style=flat-square">
  <img alt="Status"  src="https://img.shields.io/badge/durum-aktif-success?style=flat-square">
  <img alt="PRs"     src="https://img.shields.io/badge/PR-kabul%20edilir-brightgreen?style=flat-square">
</p>

### 🌐 Canlı Demo → **[plate-detection.streamlit.app](https://plate-detection.streamlit.app/)**

</div>

<hr>

## 🖼️ Ekran Görüntüsü

<div align="center">

<img alt="Plaka Tanıma Sistemi ekran görüntüsü" src="assets/screenshot.png" width="90%">

</div>

<hr>

<table>
<tr>
<td width="50%" valign="top">

### 🔍 Plaka Tespiti (Plate Detection)
Yüklenen bir görüntüdeki plakayı bulur, sınırlayıcı kutuyu (bounding box) çizer ve plakanın **kırpılmış** halini döndürür.

</td>
<td width="50%" valign="top">

### 🔤 Plaka Okuma (Plate Reading)
Plaka üzerindeki **karakterleri tespit edip etiketler**, tanınan her bölgenin üzerine etiketli kutular çizer.

</td>
</tr>
</table>

Her iki araç da tek bir çok sayfalı (multipage) Streamlit arayüzünün ve kenar çubuğu (sidebar) navigasyonunun arkasında <a href="https://github.com/ultralytics/ultralytics">Ultralytics YOLO</a> modellerini çalıştırır.

<hr>

## 📑 İçindekiler

<p>
  <a href="#%EF%B8%8F-ekran-g%C3%B6r%C3%BCnt%C3%BCs%C3%BC">Ekran Görüntüsü</a> &nbsp;•&nbsp;
  <a href="#-proje-yap%C4%B1s%C4%B1">Proje Yapısı</a> &nbsp;•&nbsp;
  <a href="#-ba%C5%9Flang%C4%B1%C3%A7-yerel-kurulum">Başlangıç</a> &nbsp;•&nbsp;
  <a href="#%EF%B8%8F-yay%C4%B1nlama-deployment">Yayınlama</a> &nbsp;•&nbsp;
  <a href="#%EF%B8%8F-teknoloji-y%C4%B1%C4%9F%C4%B1n%C4%B1">Teknolojiler</a> &nbsp;•&nbsp;
  <a href="#-lisans">Lisans</a>
</p>

<hr>

## 📁 Proje Yapısı

```text
PLATE-APP/
├── app.py                     # 🚪 Ana giriş noktası (çok sayfalı navigasyon)
├── requirements.txt           # 📦 Python bağımlılıkları
├── .gitignore
├── README.md
│
├── detection_app/
│   ├── __init__.py
│   ├── main.py                # "Plaka Tespiti" sayfası
│   ├── helper.py              # detect_plate() — tespit + kırpma
│   └── models/
│       └── tespit_best.pt     # 🧠 YOLO tespit ağırlıkları
│
└── reading_app/
    ├── __init__.py
    ├── main.py                # "Plaka Okuma" sayfası
    ├── helper.py              # detect_plate() — karakter etiketleme
    └── models/
        └── okuma_best.pt      # 🧠 YOLO okuma ağırlıkları
```

<hr>

## 🚀 Başlangıç (Yerel Kurulum)

<details open>
<summary><b>Adım adım kurulum</b></summary>

<br>

**1. Depoyu klonlayın**

```bash
git clone https://github.com/<kullanici-adiniz>/plate-app.git
cd plate-app
```

**2. Sanal ortam oluşturun** <em>(önerilir)</em>

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

**3. Bağımlılıkları yükleyin**

```bash
pip install -r requirements.txt
```

**4. Uygulamayı çalıştırın** — her zaman **depo kök dizininden**:

```bash
streamlit run app.py
```

Uygulama <kbd>http://localhost:8501</kbd> adresinde açılır.

</details>

<hr>

## ☁️ Yayınlama (Deployment)

<table>
<tr>
<th align="left">☁️ Streamlit Community Cloud</th>
<th align="left">🤗 Hugging Face Spaces</th>
</tr>
<tr>
<td valign="top">

1. Bu depoyu GitHub'a gönderin.
2. <a href="https://share.streamlit.io">share.streamlit.io</a> → **New app** açın.
3. **Main file path** alanını <code>app.py</code> olarak ayarlayın.
4. **Deploy** düğmesine tıklayın.

</td>
<td valign="top">

1. **Streamlit** SDK ile yeni bir Space oluşturun.
2. Bu depoyu Space'e gönderin.
3. Giriş dosyasının <code>app.py</code> olduğundan emin olun.

</td>
</tr>
</table>

> [!WARNING]
> **Model ağırlıkları çalışma zamanında gereklidir.** `.pt` dosyalarının her biri yalnızca
> ~6 MB olduğundan en basit yaklaşım bunları **depoya dahil etmektir** (`.gitignore` buna izin verir).
> Ağırlıkları Git dışında tutmayı tercih ederseniz <a href="https://git-lfs.com/">Git LFS</a> kullanın
> veya başlangıçta indirin — aksi halde yayınlanan uygulama modellerini yükleyemez.

<hr>

## 🛠️ Teknoloji Yığını

<div align="center">

| Katman | Teknoloji |
|:---:|:---|
| 🖥️ **Arayüz** | [Streamlit](https://streamlit.io/) |
| 🧠 **Model** | [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) |
| 🎨 **Görüntü İşleme** | [OpenCV (headless)](https://pypi.org/project/opencv-python-headless/) |
| 🔢 **Diziler / Görüntüler** | [NumPy](https://numpy.org/) · [Pillow](https://python-pillow.org/) |

</div>

<hr>

## 📄 Lisans

<p align="center">
<b>MIT Lisansı</b> altında dağıtılmaktadır. Ayrıntılar için <code>LICENSE</code> dosyasına bakın.
</p>

<div align="center">
<sub>Streamlit &amp; YOLO ile ❤️ kullanılarak geliştirildi</sub>
</div>

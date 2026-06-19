# 🔍 Smart Vision Toolkit

A lightweight, self-hosted **computer vision toolkit** with a clean web UI.
Upload an image and run real-time object detection, face anonymization,
background removal, or edge detection — all powered by OpenCV, served
through a Flask app, and ready to deploy with Docker.

![CI](https://github.com/YOUR_USERNAME/smart-vision-toolkit/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.11-blue)

---

## ✨ Features

| Mode | Description |
|---|---|
| **Object Detection** | Detects 20 common object classes (person, car, dog, etc.) using MobileNet-SSD |
| **Face Anonymization** | Detects faces with Haar cascades and blurs them for privacy |
| **Background Removal** | Isolates the foreground subject using GrabCut, outputs transparent PNG |
| **Edge Detection** | Classic Canny edge detection with Gaussian smoothing |

All processing happens server-side via OpenCV — no external API calls, no
data leaves your machine.

---

## 🖼️ Demo

1. Drag and drop (or click to browse) an image
2. Pick a mode
3. Click **Run**
4. View and download the processed result, plus JSON metadata about what was found

---

## 🚀 Quick Start

### Option A — Run locally

```bash
git clone https://github.com/YOUR_USERNAME/smart-vision-toolkit.git
cd smart-vision-toolkit

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt

cd app
python download_models.py   # fetches MobileNet-SSD weights (~23 MB)
python main.py
```

Visit **http://localhost:5000**

### Option B — Run with Docker

```bash
docker compose up --build
```

Visit **http://localhost:5000**

---

## 📁 Project Structure

```
smart-vision-toolkit/
├── app/
│   ├── main.py              # Flask routes
│   ├── vision.py             # Core OpenCV logic
│   ├── download_models.py    # Fetches pretrained weights
│   ├── models/                # (created on first run) model weights
│   ├── static/                # CSS + JS
│   ├── templates/             # HTML
│   ├── uploads/                # Temp uploaded images
│   └── outputs/                # Processed results
├── tests/
│   └── test_vision.py        # Unit tests (pytest)
├── .github/workflows/ci.yml   # Lint + test + Docker build on push
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 🧪 Running Tests

```bash
pip install pytest
pytest tests/ -v
```

---

## 🛣️ Roadmap / Good First Issues

This project is intentionally left with room to grow — great for community
contributions:

- [ ] Swap MobileNet-SSD for YOLOv8 (via `ultralytics`) for better accuracy
- [ ] Add webcam / live video stream support
- [ ] Add image filters (sepia, sketch, cartoon effect)
- [ ] Batch processing — upload multiple images at once
- [ ] Add a REST API mode (return JSON-only, no HTML) for programmatic use
- [ ] Dark/light theme toggle
- [ ] Dockerize with GPU support (CUDA) for faster inference
- [ ] Add rate limiting / file-size validation tests

Pull requests are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **CV/ML:** OpenCV (DNN module, Haar cascades, GrabCut, Canny)
- **Frontend:** Vanilla HTML/CSS/JS (no framework — easy to read and extend)
- **DevOps:** Docker, Docker Compose, GitHub Actions CI

---

## 📄 License

MIT — see [LICENSE](LICENSE). Free to use, modify, and distribute.

---

## 🙌 Acknowledgements

- [MobileNet-SSD](https://github.com/chuanqi305/MobileNet-SSD) for the object detection model
- OpenCV community for the Haar cascade face detector

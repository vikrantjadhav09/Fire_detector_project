# 🔥 Visual Fire Detection & Voice Alert System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![OpenCV](https://img.shields.io/badge/OpenCV-v4.0+-green.svg)](https://opencv.org/)
[![Status](https://img.shields.io/badge/Status-Educational-orange.svg)]()

A real-time fire detection system built with **Python**, **OpenCV**, and **Pygame**. This application uses advanced HSV color space filtering to identify flames in a video feed and triggers a voice alert when a fire is detected.

![Fire Detection Preview](fire_detection_ui_preview.png)

---

## ✨ Key Features

- **Real-time Monitoring**: Continuous webcam feed processing for instantaneous detection.
- **Accurate Color Extraction**: Uses HSV (Hue, Saturation, Value) filtering to isolate flame colors (Orange-Yellow).
- **Audio Alarm**: Integrated voice alert system using `pygame.mixer` that announces the danger.
- **Visual Feedback**: Real-time bounding text and a secondary "Fire Mask" window for technical debugging.
- **Customizable Sensitivity**: Adjustable threshold and color range to reduce false positives.

---

## 🛠️ How It Works

1.  **Preprocessing**: The webcam frame is blurred using **Gaussian Blue** to reduce noise and artifacts.
2.  **Color Conversion**: The image is converted from BGR to **HSV**, which is more robust for color detection under varying light conditions.
3.  **Masking**: A binary mask is created that isolates pixels within a specific "fire-like" spectrum (Hue: 15-35).
4.  **Thresholding**: The system counts the number of non-zero (white) pixels in the mask. If this count exceeds a user-defined **Threshold** (e.g., 25,000), an alarm is triggered.
5.  **Alert Dispatch**: The software plays a pre-generated voice message ("Fire detected! Please evacuate immediately.") without freezing the video UI.

---

## 🚀 Installation & Setup

### 1. Prerequisites
- Python 3.x installed.
- A functional webcam.
- Speakers for the audio alert.

### 2. Clone/Download the Project
```bash
git clone https://github.com/your-username/Fire_detector_project.git
cd Fire_detector_project
```

### 3. Install Dependencies
It is recommended to use a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Generate Alert Sound
Generate the localized voice alert using Google Text-to-Speech:
```bash
python setup_audio.py
```

---

## 💻 Usage

Run the main detection script:
```bash
python fire_detector.py
```
- **'q'**: Press the 'q' key on your keyboard to safely exit the application.

---

## ⚙️ Fine-Tuning

Every environment has different lighting. You can tune the sensitivity in `fire_detector.py`:

- **Threshold (`threshold`)**: 
    - 📈 **Increase** it if you get false alarms (e.g., from orange shirts or bright lights).
    - 📉 **Decrease** it if the system is too slow to detect small flames.
- **Color Range (`lower`/`upper`)**:
    - Modify the HSV bounds if your specific fire source has a different hue signature.

---

## ⚠️ Safety Disclaimer

> [!CAUTION]
> This project is for **educational and research purposes only**. It is **NOT** a replacement for professional smoke detectors, fire alarms, or fire safety protocols. The software may fail due to lighting conditions, camera quality, or physical obstructions. Never rely on this software for life-safety applications.

---

## 📜 License & Acknowledgments
- Built with [OpenCV](https://opencv.org/) for computer vision.
- Audio powered by [gTTS](https://github.com/pndurette/gTTS) and [Pygame](https://www.pygame.org/).
- Demo UI design inspired by modern safety monitoring dashboards.

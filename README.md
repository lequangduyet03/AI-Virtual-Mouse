# AI Virtual Mouse with Gesture Control 🖐️🖱️

An **AI Virtual Mouse** system that enables users to control mouse actions **without a physical mouse**, using **real-time hand gestures captured by a webcam**.

This project supports:
- 🖱️ Cursor movement
- 👆 Left click
- 🖐️ Scroll up / down (dynamic speed)

Built using **Computer Vision and Hand Tracking**, the system provides smooth, intuitive, and real-time interaction.

---

## 📋 Table of Contents
- [Overview](#-overview)
- [Features](#-features)
- [Technologies Used](#-technologies-used)
- [System Design](#-system-design)
- [Gesture Mapping](#-gesture-mapping)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Results](#-results)
- [Limitations](#-limitations)
- [Future Improvements](#-future-improvements)

---

## 🎯 Overview

This project applies **MediaPipe Hand Tracking** to detect hand landmarks in real time and map hand gestures to mouse operations at the operating system level.

The system focuses on:
- Real-time hand landmark detection
- Robust gesture-based mode switching
- Smooth cursor movement with jitter reduction
- Scroll control with speed adaptation based on hand position

---

## ✨ Features

- ✅ Real-time hand tracking (21 landmarks)
- ✅ Smooth mouse movement using index finger
- ✅ Left-click gesture using index + middle fingers
- ✅ Scroll up / down using three-finger gesture
- ✅ Dynamic scroll speed based on hand position
- ✅ Visual feedback (mode display, frame guides, FPS)

---

## 🛠️ Technologies Used

- **Python 3.8+**
- **OpenCV** – webcam input and visualization
- **MediaPipe** – real-time hand landmark detection
- **NumPy** – coordinate interpolation and smoothing
- **AutoPy** – mouse movement and click control
- **PyAutoGUI** – scroll control

---

## 🧠 System Design

### 1️⃣ Hand Detection & Landmark Extraction
- Uses **MediaPipe Hands** to detect a single hand
- Extracts **21 hand landmarks** per frame

### 2️⃣ Gesture Recognition
- Determines finger states (up / down)
- Uses rule-based gesture logic for mode switching

### 3️⃣ Coordinate Mapping & Smoothing
- Maps webcam coordinates to screen resolution
- Applies exponential smoothing to reduce cursor jitter:
```python
clocX = plocX + (x_mapped - plocX) / smoothening
clocY = plocY + (y_mapped - plocY) / smoothening
4️⃣ Scroll Control Logic

Calculates the average Y-position of three fingertips

Uses a mid-frame reference line to determine scroll direction

Scroll speed increases as the hand moves farther from the center

✋ Gesture Mapping
Gesture	Mode	Action
☝️ Index finger	MOVE	Move mouse cursor
✌️ Index + Middle	CLICK	Left mouse click
🖐️ Index + Middle + Ring	SCROLL	Scroll up / down
⚙️ Installation
1️⃣ Clone the repository
git clone https://github.com/your-username/ai-virtual-mouse
cd ai-virtual-mouse
2️⃣ Install dependencies
pip install opencv-python mediapipe numpy autopy pyautogui

⚠️ Notes:

A functional webcam is required

pyautogui.FAILSAFE is disabled to avoid unintended interruptions

Scroll behavior may vary slightly depending on OS

🚀 Usage

Run the main application:

python AIVirtualMouseProject.py
Visual Guides

Purple frame: active movement area

Horizontal center line: scroll reference

On-screen mode indicator: MOVE / CLICK / SCROLL

FPS counter for performance monitoring

📁 Project Structure
AI-Virtual-Mouse/
│
├── AIVirtualMouseProject.py   # Main application logic
├── HandTrackingModule.py      # Hand detection & gesture utilities
├── README.md
📈 Results

Real-time interaction with 25–35 FPS

Smooth cursor movement with low latency

Stable gesture recognition under normal lighting

Scroll speed adapts naturally to hand position

⚠️ Limitations

Performance may degrade in low-light conditions

Background clutter can affect detection accuracy

Currently supports:

Left click only

Vertical scroll only

Single-hand interaction

🚧 Future Improvements

🖱️ Right-click gesture support

📉 Kalman Filter or EMA for advanced smoothing

🖐️ Multi-hand interactions (zoom, rotate)

🧠 ML/DL-based gesture classification

🖥️ GUI for sensitivity and mode configuration

🎥 Gesture recording and dataset creation

👤 Author

Le Duyet
Data Scientist | Computer Vision | AI
Vietnam 🇻🇳
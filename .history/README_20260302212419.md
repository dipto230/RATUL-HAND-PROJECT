# Hand Detection Project (Python + MediaPipe + Arduino)

This project detects hand movements using your webcam and can send signals to Arduino for hardware interaction.

---

# 📦 Project Requirements

Make sure you have the following installed:

* Python 3.9 or later
* Arduino IDE
* Git (optional)
* Webcam

---

# 📁 Project Setup Guide

Follow these steps after downloading or cloning the project.

## 1. Clone or Download Project

If using Git:

```bash
git clone <your-repo-link>
cd RATUL-HAND-PROJECT
```

Or download ZIP and extract.

---

## 2. Create Virtual Environment

Open terminal in project folder and run:

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows (PowerShell):

```bash
venv\Scripts\activate
```

### Windows (CMD):

```bash
venv\Scripts\activate.bat
```

### Mac/Linux:

```bash
source venv/bin/activate
```

You should see:

```bash
(venv)
```

---

## 4. Install Required Libraries

Run:

```bash
pip install -r requirements.txt
```

If requirements.txt is not available, install manually:

```bash
pip install mediapipe opencv-python pyserial numpy
```

---

## 5. Run the Hand Detection Script

```bash
python hand_test.py
```

Your webcam will open and start detecting hands.

---

# 🤖 Arduino Setup

1. Open Arduino IDE
2. Connect Arduino via USB
3. Open the Arduino code file (.ino)
4. Select:

* Tools → Board → Your Arduino Model
* Tools → Port → Select correct COM port

5. Click **Upload**

---

# 📂 Project Structure

```
RATUL-HAND-PROJECT/
│
├── venv/                # Virtual environment
├── hand_test.py        # Main hand detection script
├── requirements.txt    # Python dependencies
├── arduino_code.ino    # Arduino code
└── README.md
```

---

# ⚠️ Troubleshooting

## Camera not opening

Make sure no other app is using the camera.

---

## mediapipe error

Run:

```bash
pip install mediapipe --upgrade
```

---

## Serial port error

Check Arduino COM port and update in Python code.

Example:

```python
serial.Serial('COM3', 9600)
```

---

# ✅ How Others Can Run This Project

Anyone can run this project by:

1. Downloading the project
2. Creating virtual environment
3. Installing requirements
4. Running hand_test.py

---

# 👨‍💻 Author

Your Name: Dipto
Project: Hand Detection with Arduino

---

# ⭐ Optional

You can improve this project by adding:

* Finger counting
* Gesture control
* Robot control
* Home automation

---

**Project Ready to Use 🚀**

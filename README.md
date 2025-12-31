# 🚀 Subway Surfers Virtual Controller 🖐️🎮
> A real-time computer vision project to control Subway Surfers using hand gestures.

Control the Subway Surfers game using **hand gestures** in real time with the help of computer vision.

This project uses a webcam to detect hand movements and converts them into keyboard actions, allowing hands-free gameplay.

---

## 🔧 Technologies Used
- **Python**
- **OpenCV** – video capture & image processing
- **MediaPipe** – real-time hand landmark detection
- **PyAutoGUI** – keyboard automation
- **BlueStacks Emulator** – run Subway Surfers on PC

---

## 🧠 How It Works
1. Webcam captures live video
2. MediaPipe detects hand landmarks
3. Finger count & gestures are identified
4. Gestures are mapped to keyboard keys
5. PyAutoGUI sends key presses to the game

---

## 🎮 Gesture Controls
| Gesture | Action |
|-------|--------|
| 1 Finger | Move Left |
| 2 Fingers | Move Right |
| 3 Fingers | Jump |
| 4 Fingers | Roll |
| 5 Fingers | Pause / Special |

---

## ▶️ How to Run
```bash
pip install -r requirements.txt
python virtual_controller.py

# 🎯 Gesture Target Shooter

A real-time **hand-gesture controlled shooting game** built with **Python**, **Pygame**, **OpenCV**, and **MediaPipe**.
Instead of mouse or keyboard input, the game uses **webcam hand tracking** to aim and shoot targets on screen.

This project was built **from scratch for learning, architecture practice, and portfolio development** — not as a tutorial clone.

---

## 🕹️ Gameplay Overview

* Starting screen with **Play Game / Options / Quit**, navigated with the same hand (point and pinch to tap)
* **Options**: set starting lives (1-5 or infinite via the Lives popup: Up / Down / Infinity), toggle infinite ammo and sound on/off; saved to `settings.json`
* Move your **index finger** to aim (tracked via webcam, smoothed to cut jitter)
* **Pinch gesture** (index + thumb) fires a bullet; the magazine holds 6 shots
* **Open palm** reloads the magazine
* Targets spawn from the bottom and move upward: normal, fast, armored (two hits) and zigzag
* Hitting a target increases your score; quick consecutive kills build a combo multiplier
* Escaped targets cost a life; lose all 3 lives and it is game over
* Spawn rate and target speed ramp up as your score grows
* Best score is saved to `highscore.json`
* No webcam? The game falls back to the mouse (left click shoots, right click reloads)
* Visual + sound feedback on hit and shoot

Think *Fruit Ninja-style interaction*, but with **gesture-based shooting instead of slicing**.

---

## 🧠 Key Features

* 🎥 **Real-time hand tracking** using MediaPipe
* 🖐️ **Gesture-based shooting** (pinch detection)
* ⏱️ **Frame-rate independent movement** using delta time
* 🧩 **Modular game architecture**
* 🔊 Optional **sound effects**
* 🎯 Visual hit feedback
* 🧪 Designed for easy extensibility (new targets, gestures, mechanics)

---

## 🏗️ Project Architecture

The project is intentionally structured to separate responsibilities clearly:

```
gesture-target-shooter/
│
├── src/
│   ├── main.py                # Application entry point & game loop
│   │
│   ├── input/
│   │   ├── hand_tracker.py    # Webcam + MediaPipe input abstraction
│   │   └── mouse_tracker.py   # Mouse fallback input
│   │
│   ├── game/settings.py       # Lives and sound options (persisted)
│   │
│   ├── game/
│   │   ├── game_state.py      # Core game logic & collision handling
│   │   ├── target.py          # Target entity
│   │   ├── bullet.py          # Bullet entity
│   │   └── spawner.py         # Time-based target spawning
│   │
│   ├── physics/
│   │   └── motion.py          # Pure movement math
│   │
│   ├── rendering/
│   │   ├── renderer.py        # Drawing & sound playback
│   │   ├── crosshair.py       # Crosshair rendering
│   │   └── menu.py            # Menu buttons and hit testing
│   │
│   └── utils/
│       ├── constants.py       # Global configuration & tuning
│       └── helpers.py         # Math helpers (e.g., distance)
│
├── assets/
|   ├── demo.gif
│   └── sounds/
│       ├── shoot.wav
│       └── hit.wav
│
├── tests/
│   └── test_game.py           # Headless logic tests
├── requirements.txt
└── README.md
```

### Design Principles Used

* **Single Responsibility Principle**
* **Input abstraction** (gesture logic isolated from game logic)
* **Centralized collision handling**
* **Pure functions for physics**
* **Renderer does not mutate game state**

---

## 🔧 Tech Stack

* **Python 3**
* **Pygame** – rendering, game loop, audio
* **OpenCV** – webcam capture
* **MediaPipe** – hand landmark detection

---

## ▶️ How to Run

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Run the game

```bash
python src/main.py
```

> ⚠️ Make sure a webcam is connected.

### 3️⃣ Run the tests

```bash
python -m unittest discover -s tests
```

---

## 🖐️ Controls

| Action  | Gesture / key        |
| ------- | -------------------- |
| Aim     | Move index finger    |
| Shoot   | Pinch index + thumb  |
| Tap menu button | Pinch while hovering |
| Reload  | Open palm            |
| Restart | Space (on game over) |
| Back (options) | Esc          |
| Quit    | Close window or Esc  |

Without a webcam the game falls back to mouse input: left click shoots and taps buttons, right click reloads.

---

## ⚙️ Configuration

All tunable parameters are centralized in:

```
src/utils/constants.py
```

Examples:

* Screen size
* Spawn rate
* Speeds
* Colors
* Gesture threshold
* Sound enable/disable

This allows easy experimentation without touching logic.

---

## 📈 What I Learned

* Designing a **real-time input system** using computer vision
* Managing **frame-rate independent game loops**
* Structuring a project for **scalability and readability**
* Separating **rendering, logic, physics, and input**
* Debugging real-time gesture noise and edge cases

---

## 🚀 Possible Extensions

* Multiple target types (fast, zig-zag, armored)
* Combo / multiplier scoring
* Mouse / keyboard fallback input
* Gesture-based reload or power-ups
* Web version using WebCam API + Three.js

---

## 📌 Notes

This project was built **for learning and portfolio purposes**, not as a commercial game.
The focus was on **clean architecture and systems thinking**, not graphics complexity.

---

## 👤 Author

Built by **Yashwanth**
(Feel free to explore the code and extend it!)

---

![Gameplay Demo](assets/demo.gif)

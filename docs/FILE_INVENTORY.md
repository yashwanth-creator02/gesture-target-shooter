# File Inventory

| Path | Role |
| --- | --- |
| `AGENTS.md` | Project overview, verification notes, shared agent rules. |
| `README.md` | Project description, setup, controls, architecture, extension ideas. |
| `requirements.txt` | Pinned Python dependencies (UTF-8): pygame, numpy, mediapipe, protobuf. |
| `tests/test_game.py` | Headless unittest suite for collision, combo, lives, game over, high score, target kinds, settings, spawner, math. |
| `LICENSE` | MIT license. |
| `.gitignore` | Python ignores; `test/` is ignored. |
| `src/main.py` | Entry point, pygame loop, gesture-to-shot rising edge, render order. |
| `src/input/hand_tracker.py` | Webcam capture, MediaPipe hands, pinch (shoot), open palm (reload), aim smoothing. |
| `src/input/mouse_tracker.py` | Mouse fallback input (left shoot, right reload). |
| `src/game/game_state.py` | Entity lists, movement, collision, combo score, lives, game over, high score persistence. |
| `src/game/settings.py` | User options (lives 1-5 or infinite, infinite ammo, sound on/off), persisted to `settings.json`. |
| `src/game/target.py` | Target entity: kind (normal/fast/armored/zigzag), hp, movement, hit timer. |
| `src/game/bullet.py` | Bullet entity: upward movement, off-screen check. |
| `src/game/spawner.py` | Timed random target spawning with score-based difficulty ramp. |
| `src/physics/motion.py` | `move_up(y, speed, dt)` pure function. |
| `src/rendering/renderer.py` | Pygame drawing, HUD, pause/game-over screens, sound loading and playback. |
| `src/rendering/crosshair.py` | Crosshair drawing. |
| `src/rendering/menu.py` | Menu button layout, hover and tap hit testing. |
| `src/utils/constants.py` | All tunable constants (screen, colors, speeds, thresholds, flags). |
| `src/utils/helpers.py` | `get_distance(x1, y1, x2, y2)`. |
| `assets/demo.gif` | Gameplay demo referenced by README. |
| `assets/sounds/shoot.wav` | Shoot sound effect. |
| `assets/sounds/hit.wav` | Hit sound effect. |

Untracked (gitignored): `test/` scratch scripts (`test.py`, `test2.py`, `test3.py`), `__pycache__/`.

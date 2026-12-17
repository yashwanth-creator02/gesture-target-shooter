"""
Global constants for the game.
"""

# --- Display & Visuals ---
# Dimensions for the Pygame window
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Color definitions (RGB tuples)
BACKGROUND_COLOR = (0, 0, 0)  # Black
CROSSHAIR_COLOR = (50, 200, 50)  # Green
BULLET_COLOR = (255, 255, 0)  # Yellow
TEXT_COLOR = (255, 255, 255)
FLASH_COLOR = (255, 255, 255)

# --- Menu Buttons ---
BUTTON_WIDTH = 300
BUTTON_HEIGHT = 56
BUTTON_FILL = (30, 30, 35)
BUTTON_FILL_HOVER = (75, 75, 90)
BUTTON_BORDER = (200, 200, 200)

# --- Gameplay Settings ---
# Time interval (in seconds) that the Spawner waits before creating a new target
SPAWN_RATE = 1.5
# Difficulty ramp: spawn interval shrinks and target speed grows with score
MIN_SPAWN_RATE = 0.5
SPAWN_RATE_RAMP = 0.01  # Seconds removed per score point
SPEED_RAMP_PER_POINT = 0.01  # Extra speed multiplier per score point
MAX_SPEED_BONUS = 1.0  # Cap on extra multiplier (2x speed max)
# Radius for collision detection and rendering of targets
TARGET_RADIUS = 20
# Vertical movement velocity for targets
TARGET_SPEED = 100  # Pixels per second
# Target kinds: speed multiplier, hit points, zigzag amplitude, spawn weight, color
TARGET_KINDS = {
    "normal": {"speed": 1.0, "hp": 1, "zigzag": 0, "weight": 50, "color": (200, 50, 50)},
    "fast": {"speed": 1.8, "hp": 1, "zigzag": 0, "weight": 25, "color": (255, 140, 0)},
    "armored": {"speed": 0.7, "hp": 2, "zigzag": 0, "weight": 15, "color": (130, 130, 150)},
    "zigzag": {"speed": 0.9, "hp": 1, "zigzag": 50, "weight": 10, "color": (180, 60, 200)},
}
ZIGZAG_FREQUENCY = 4.0  # Radians per second

# --- Lives, Combo & Scoring ---
START_LIVES = 3
MIN_LIVES = 1
MAX_LIVES = 5
COMBO_WINDOW = 1.5  # Seconds between kills to keep a combo alive
MAX_COMBO = 5

# --- Projectile Settings ---
# Radius of the bullet circle
BULLET_RADIUS = 5
# Velocity of the bullet (must exceed TARGET_SPEED or bullets can never catch a target)
BULLET_SPEED = 600
MAG_SIZE = 6  # Shots before an open-palm reload

# --- Input & Logic ---
# The normalized distance (0.0 to 1.0) between fingers required to trigger a shoot action
PINCH_THRESHOLD = 0.05  # Sensitivity for the shooting gesture
AIM_SMOOTHING = 0.35  # Weight of each new sample in the aim filter (lower is smoother)
PAUSE_HAND_LOSS = 1.0  # Seconds without a hand before the game pauses
# Duration (in seconds) the hit target remains in the "white flash" state
HIT_LIFETIME = 0.05  # How long the 'flash' effect stays
# Toggle for pygame.mixer initialization
ENABLE_SOUND = True
# Toggle for showing the raw OpenCV webcam feed with MediaPipe landmarks
ENABLE_DEBUG_CAM = True

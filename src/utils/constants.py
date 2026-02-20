"""
Global constants for the game.
"""

# --- Display & Visuals ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

BACKGROUND_COLOR = (0, 0, 0)  # Black
TARGET_COLOR = (200, 50, 50)  # Red
CROSSHAIR_COLOR = (50, 200, 50)  # Green
BULLET_COLOR = (255, 255, 0)  # Yellow (Changed for better visibility)

# --- Gameplay Settings ---
SPAWN_RATE = 1.5  # Seconds between new targets
TARGET_RADIUS = 20
TARGET_SPEED = 100  # Pixels per second

# --- Projectile Settings ---
BULLET_RADIUS = 5  # Slightly larger for better visual feedback
BULLET_SPEED = 500  # Fast bullets feel much better than slow ones

# --- Input & Logic ---
PINCH_THRESHOLD = 0.05  # Sensitivity for the shooting gesture
HIT_LIFETIME = 0.05  # How long the 'flash' effect stays
ENABLE_SOUND = True

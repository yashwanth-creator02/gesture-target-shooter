"""
Global constants for the game.
"""

# --- Display & Visuals ---
# Dimensions for the Pygame window
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Color definitions (RGB tuples)
BACKGROUND_COLOR = (0, 0, 0)  # Black
TARGET_COLOR = (200, 50, 50)  # Red
CROSSHAIR_COLOR = (50, 200, 50)  # Green
BULLET_COLOR = (255, 255, 0)  # Yellow (Changed for better visibility)

# --- Gameplay Settings ---
# Time interval (in seconds) that the Spawner waits before creating a new target
SPAWN_RATE = 1.5
# Radius for collision detection and rendering of targets
TARGET_RADIUS = 20
# Vertical movement velocity for targets
TARGET_SPEED = 100  # Pixels per second

# --- Projectile Settings ---
# Radius of the bullet circle
BULLET_RADIUS = 5  # Slightly larger for better visual feedback
# Velocity of the bullet (matched to target speed for consistent physics)
BULLET_SPEED = TARGET_SPEED  # Fast bullets feel much better than slow ones

# --- Input & Logic ---
# The normalized distance (0.0 to 1.0) between fingers required to trigger a shoot action
PINCH_THRESHOLD = 0.05  # Sensitivity for the shooting gesture
# Duration (in seconds) the hit target remains in the "white flash" state
HIT_LIFETIME = 0.05  # How long the 'flash' effect stays
# Toggle for pygame.mixer initialization
ENABLE_SOUND = True
# Toggle for showing the raw OpenCV webcam feed with MediaPipe landmarks
ENABLE_DEBUG_CAM = False

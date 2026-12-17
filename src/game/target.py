"""
Target entity.
"""

import math

import physics.motion as motion
import utils.constants as const


class Target:
    def __init__(self, x, y, kind="normal", speed_scale=1.0):
        spec = const.TARGET_KINDS[kind]
        self.kind = kind
        self.color = spec["color"]

        # Starting coordinates for the target
        self.x = x
        self.y = y
        self.base_x = x
        self.age = 0.0

        # Boolean to track if the target has been struck by a bullet
        self.hit = False
        # Countdown timer to keep the target on-screen for a 'death' effect
        self.hit_timer = 0.0
        self.hp = spec["hp"]
        self.amplitude = spec["zigzag"]

        # Physical attributes pulled from the central constants module
        self.size = const.TARGET_RADIUS
        self.speed = const.TARGET_SPEED * spec["speed"] * speed_scale

    def on_hit(self):
        """
        Apply one hit. Returns True when the target is destroyed.
        """
        self.hp -= 1
        if self.hp > 0:
            return False
        self.hit = True
        self.hit_timer = const.HIT_LIFETIME
        return True

    def update(self, dt):
        """
        Update target position.
        """
        # Only move the target if it hasn't been hit yet
        if self.hit:
            # If hit, freeze movement and tick down the remaining visible time
            self.hit_timer -= dt
            return

        self.age += dt
        self.y = motion.move_up(self.y, self.speed, dt)
        if self.amplitude:
            wave = math.sin(self.age * const.ZIGZAG_FREQUENCY) * self.amplitude
            self.x = min(
                const.SCREEN_WIDTH - self.size,
                max(self.size, self.base_x + wave),
            )

    def is_off_screen(self):
        """
        Check if target has left the screen.
        """
        # Returns True if the entire radius of the target has passed the top of the screen (y < 0)
        return self.y + self.size < 0

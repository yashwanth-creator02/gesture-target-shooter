"""
Target entity.
"""

import physics.motion as motion
import utils.constants as const


class Target:
    def __init__(self, x, y):
        # Starting coordinates for the target
        self.x = x
        self.y = y
        # Boolean to track if the target has been struck by a bullet
        self.hit = False
        # Countdown timer to keep the target on-screen for a 'death' effect
        self.hit_timer = 0.0

        # Physical attributes pulled from the central constants module
        self.size = const.TARGET_RADIUS
        self.speed = const.TARGET_SPEED

    def on_hit(self):
        """
        Triggers the hit state and initializes the lifetime countdown.
        """
        self.hit = True
        self.hit_timer = const.HIT_LIFETIME

    def update(self, dt):
        """
        Update target position.
        """
        # Only move the target if it hasn't been hit yet
        if not self.hit:
            self.y = motion.move_up(self.y, self.speed, dt)
        else:
            # If hit, freeze movement and tick down the remaining visible time
            self.hit_timer -= dt

    def is_off_screen(self):
        """
        Check if target has left the screen.
        """
        # Returns True if the entire radius of the target has passed the top of the screen (y < 0)
        return self.y + self.size < 0

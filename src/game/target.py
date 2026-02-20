"""
Target entity.
"""

import physics.motion as motion
import utils.constants as const


class Target:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.hit = False
        self.hit_timer = 0.0

        self.size = const.TARGET_RADIUS
        self.speed = const.TARGET_SPEED

    def on_hit(self):
        self.hit = True
        self.hit_timer = 0.05  # seconds

    def update(self, dt):
        """
        Update target position.
        """
        self.y = motion.move_up(self.y, self.speed, dt)
        if self.hit:
            self.hit_timer -= dt

    def is_off_screen(self):
        """
        Check if target has left the screen.
        """
        if self.y + self.size < 0:
            return True
        else:
            return False

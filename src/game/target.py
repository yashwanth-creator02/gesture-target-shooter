"""
Target entity.
"""

import physics.motion as motion
import utils.constants as const


class Target:
    def __init__(self, x, y):
        # TODO: store position
        self.x = x
        self.y = y

        # TODO: load size and speed from constants
        self.size = const.TARGET_RADIUS
        self.speed = const.TARGET_SPEED

    def update(self, dt):
        """
        Update target position.
        """
        # TODO: update y using physics.motion

        self.y = motion.move_up(self.y, self.speed, dt)

    def is_off_screen(self):
        """
        Check if target has left the screen.
        """
        # TODO: return True if target is above screen
        if self.y + self.size < 0:
            return True
        else:
            return False

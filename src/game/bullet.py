"""
Bullet entity.
"""

import physics.motion as motion
import utils.constants as const


class Bullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.size = const.BULLET_RADIUS
        self.speed = const.BULLET_SPEED

    def update(self, dt):
        """
        Move bullet upward.
        """
        self.y = motion.move_up(self.y, self.speed, dt)

    def is_off_screen(self):
        return self.y + self.size < 0

"""
Target spawning logic.
"""

import random

import utils.constants as const
from game.target import Target


class Spawner:
    def __init__(self):
        # TODO: initialize spawn timer
        self.spawn_rate = 1.5
        self.spawn_timer = 0.0

    def update(self, dt):
        """
        Decide whether to spawn a new target.
        """
        # TODO: update internal timer
        self.spawn_timer += dt

        # TODO: return Target or None

        if self.spawn_timer >= self.spawn_rate:
            self.spawn_timer = 0

            x = random.randint(
                const.TARGET_RADIUS, const.SCREEN_WIDTH - const.TARGET_RADIUS
            )
            y = const.SCREEN_HEIGHT + const.TARGET_RADIUS
            target = Target(x, y)

            return target
        else:
            return None

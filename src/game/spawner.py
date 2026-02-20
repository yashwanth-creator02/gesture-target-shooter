"""
Target spawning logic.
"""

import random

import utils.constants as const
from game.target import Target


class Spawner:
    def __init__(self):
        self.spawn_rate = const.SPAWN_RATE
        self.spawn_timer = 0.0

    def update(self, dt):
        """
        Decide whether to spawn a new target.
        """
        self.spawn_timer += dt

        if self.spawn_timer >= self.spawn_rate:
            self.spawn_timer -= self.spawn_rate

            x = random.randint(
                const.TARGET_RADIUS, const.SCREEN_WIDTH - const.TARGET_RADIUS
            )
            y = const.SCREEN_HEIGHT + const.TARGET_RADIUS
            target = Target(x, y)

            return target
        else:
            return None

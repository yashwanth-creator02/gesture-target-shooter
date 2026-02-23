"""
Target spawning logic.
"""

import random

import utils.constants as const
from game.target import Target


class Spawner:
    def __init__(self):
        # Time interval between target spawns
        self.spawn_rate = const.SPAWN_RATE
        # Accumulator for delta time to track spawn timing
        self.spawn_timer = 0.0

    def update(self, dt):
        """
        Decide whether to spawn a new target.
        """
        # Increment timer by elapsed frame time
        self.spawn_timer += dt

        # Check if enough time has passed to trigger a spawn
        if self.spawn_timer >= self.spawn_rate:
            # Reset timer while preserving any overflow for timing accuracy
            self.spawn_timer -= self.spawn_rate

            # Randomize horizontal position within screen bounds,
            # accounting for the target's radius to avoid clipping
            x = random.randint(
                const.TARGET_RADIUS, const.SCREEN_WIDTH - const.TARGET_RADIUS
            )
            # Position target just below the screen height to transition into view
            y = const.SCREEN_HEIGHT + const.TARGET_RADIUS
            target = Target(x, y)

            return target
        else:
            # No spawn triggered this frame
            return None

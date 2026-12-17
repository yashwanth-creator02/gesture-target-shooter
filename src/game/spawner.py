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

    def reset(self):
        self.spawn_timer = 0.0

    def update(self, dt, score=0):
        """
        Decide whether to spawn a new target.
        """
        # Difficulty ramp: higher score means faster spawns and faster targets
        rate = max(const.MIN_SPAWN_RATE, const.SPAWN_RATE - score * const.SPAWN_RATE_RAMP)
        speed_scale = 1.0 + min(
            const.MAX_SPEED_BONUS, score * const.SPEED_RAMP_PER_POINT
        )

        # Increment timer by elapsed frame time
        self.spawn_timer += dt

        # Check if enough time has passed to trigger a spawn
        if self.spawn_timer >= rate:
            # Reset timer while preserving any overflow for timing accuracy
            self.spawn_timer -= rate

            # Randomize horizontal position within screen bounds,
            # accounting for the target's radius to avoid clipping
            x = random.randint(
                const.TARGET_RADIUS, const.SCREEN_WIDTH - const.TARGET_RADIUS
            )
            # Position target just below the screen height to transition into view
            y = const.SCREEN_HEIGHT + const.TARGET_RADIUS

            kinds = list(const.TARGET_KINDS)
            weights = [const.TARGET_KINDS[k]["weight"] for k in kinds]
            kind = random.choices(kinds, weights)[0]
            return Target(x, y, kind, speed_scale)

        # No spawn triggered this frame
        return None

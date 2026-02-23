"""
Defines the Bullet entity and its movement logic within the game world.
"""

import physics.motion as motion
import utils.constants as const


class Bullet:
    """
    Represents a projectile fired by a player or entity.
    """

    def __init__(self, x, y):
        """
        Initialize the bullet's position and physical attributes.

        Args:
            x (float): The initial horizontal position.
            y (float): The initial vertical position.
        """
        self.x = x
        self.y = y

        # Pull dimensions and velocity from global constants
        self.size = const.BULLET_RADIUS
        self.speed = const.BULLET_SPEED

    def update(self, dt):
        """
        Update the bullet's position based on elapsed time.

        Args:
            dt (float): Delta time (time passed since the last frame).
        """
        # Vertical movement logic handled by the motion physics module
        self.y = motion.move_up(self.y, self.speed, dt)

    def is_off_screen(self):
        """
        Check if the bullet has traveled beyond the top boundary of the screen.

        Returns:
            bool: True if the bullet is no longer visible, False otherwise.
        """
        # Using the size offset ensures the bullet is completely off-screen
        # before being flagged for removal.
        return self.y + self.size < 0

"""
Crosshair rendering.
"""

import pygame

import utils.constants as const


class Crosshair:
    def __init__(self, size=20, thickness=2):
        self.size = size
        self.thickness = thickness

    def draw(self, surface, x, y):
        # Using variables to make the crosshair "tunable"
        color = const.CROSSHAIR_COLOR

        # Horizontal Line
        pygame.draw.line(
            surface, color, (x - self.size, y), (x + self.size, y), self.thickness
        )
        # Vertical Line
        pygame.draw.line(
            surface, color, (x, y - self.size), (x, y + self.size), self.thickness
        )
        # Inner Circle
        pygame.draw.circle(surface, color, (x, y), self.size // 2, self.thickness)

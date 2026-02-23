"""
Crosshair rendering.
"""

import pygame

import utils.constants as const


class Crosshair:
    def __init__(self, size=20, thickness=2):
        # The radius/extent of the crosshair lines
        self.size = size
        # Line width for the drawing primitives
        self.thickness = thickness

    def draw(self, surface, x, y):
        # Using variables to make the crosshair "tunable"
        # Color is fetched from the centralized constants module
        color = const.CROSSHAIR_COLOR

        # Horizontal Line: Drawn from left to right, centered on (x, y)
        pygame.draw.line(
            surface, color, (x - self.size, y), (x + self.size, y), self.thickness
        )

        # Vertical Line: Drawn from top to bottom, centered on (x, y)
        pygame.draw.line(
            surface, color, (x, y - self.size), (x, y + self.size), self.thickness
        )

        # Inner Circle: Adds a focal point at the intersection of the lines
        # The radius is half the size of the crosshair arms
        pygame.draw.circle(surface, color, (x, y), self.size // 2, self.thickness)

"""
Rendering system.
"""

import pygame

import utils.constants as const
from rendering.crosshair import Crosshair as ch


class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.crosshair = ch()

    def clear(self):
        # TODO: fill background color
        self.screen.fill(const.BACKGROUND_COLOR)

    def draw_targets(self, targets):
        # TODO: draw each target
        for t in targets:
            pygame.draw.circle(
                self.screen, const.TARGET_COLOR, (int(t.x), int(t.y)), t.size
            )

    def draw_crosshair(self, x, y):
        # TODO: delegate to Crosshair
        self.crosshair.draw(self.screen, x, y)

        pass

    def present(self):
        # TODO: update display
        pygame.display.flip()

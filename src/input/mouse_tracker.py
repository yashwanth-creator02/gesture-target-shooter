"""
Mouse fallback input with the same interface as HandTracker.
Left button shoots, right button reloads.
"""

import pygame

import utils.constants as const


class MouseTracker:
    def get_input(self):
        x, y = pygame.mouse.get_pos()
        left, _, right = pygame.mouse.get_pressed()
        return {
            "aim": (x / const.SCREEN_WIDTH, y / const.SCREEN_HEIGHT),
            "shoot": left,
            "reload": right,
        }

    def release(self):
        pass

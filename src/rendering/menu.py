"""
Menu screens: button layout, hover and tap hit testing. No drawing here.
"""

import pygame

import utils.constants as const


class Button:
    def __init__(self, label, y, action):
        self.label = label
        self.action = action
        self.hover = False
        self.rect = pygame.Rect(0, 0, const.BUTTON_WIDTH, const.BUTTON_HEIGHT)
        self.rect.center = (const.SCREEN_WIDTH // 2, y)

    def hit(self, x, y):
        return self.rect.collidepoint(x, y)


class Menu:
    def __init__(self):
        self.screen = "main"  # "main" or "options"

    def buttons(self, settings):
        if self.screen == "main":
            return [
                Button("Play Game", 260, "play"),
                Button("Options", 340, "options"),
                Button("Quit", 420, "quit"),
            ]
        sound = "ON" if settings.sound else "OFF"
        return [
            Button(f"Lives: {settings.lives}", 220, "lives"),
            Button(f"Sound: {sound}", 300, "sound"),
            Button("Back", 380, "back"),
        ]

    def hover(self, buttons, aim):
        """Mark the button under the aim point, if any, and return it."""
        for b in buttons:
            b.hover = aim is not None and b.hit(*aim)
        return next((b for b in buttons if b.hover), None)

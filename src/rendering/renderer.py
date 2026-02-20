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
        """
        Draw each target. If the target has been marked as 'hit',
        render it with a visual feedback effect.
        """
        for t in targets:
            # Check if the target object has a 'hit' attribute set to True
            # We use getattr in case the Target class hasn't implemented .hit yet
            is_hit = getattr(t, "hit", False)

            if is_hit:
                # Visual Feedback: Draw a bright white circle to simulate a flash
                pygame.draw.circle(
                    self.screen,
                    (255, 255, 255),  # Pure White flash
                    (int(t.x), int(t.y)),
                    t.size,
                )
            else:
                # Normal Rendering
                pygame.draw.circle(
                    self.screen, const.TARGET_COLOR, (int(t.x), int(t.y)), t.size
                )

    def draw_crosshair(self, x, y):
        # TODO: delegate to Crosshair
        self.crosshair.draw(self.screen, x, y)

    def draw_bullets(self, bullets):
        # TODO: draw bullets
        for b in bullets:
            pygame.draw.circle(
                self.screen, const.BULLET_COLOR, (int(b.x), int(b.y)), b.size
            )

    def present(self):
        # TODO: update display
        pygame.display.flip()

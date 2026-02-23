"""
Rendering system.
"""

import pygame

import utils.constants as const
from rendering.crosshair import Crosshair as ch


class Renderer:
    def __init__(self, screen):
        # Reference to the main Pygame display surface
        self.screen = screen
        # Instance of the Crosshair class for UI rendering
        self.crosshair = ch()

        # Initialize the font module and define the HUD text style
        pygame.font.init()
        self.font = pygame.font.SysFont("Arial", 32, bold=True)

        # Optional audio initialization based on global settings
        if const.ENABLE_SOUND:
            try:
                pygame.mixer.init()
                # Load sound effects; fails gracefully if files are missing
                self.shoot_sound = pygame.mixer.Sound("assets/sounds/shoot.wav")
                self.hit_sound = pygame.mixer.Sound("assets/sounds/hit.wav")
            except pygame.error:
                # Disable sounds if initialization fails
                self.shoot_sound = None
                self.hit_sound = None

    def play_shoot(self):
        """Triggers the shooting sound effect."""
        if self.shoot_sound:
            self.shoot_sound.play()

    def play_hit(self):
        """Triggers the target impact sound effect."""
        if self.hit_sound:
            self.hit_sound.play()

    def clear(self):
        """Wipes the screen with the background color for the next frame."""
        self.screen.fill(const.BACKGROUND_COLOR)

    def draw_targets(self, targets):
        """
        Draw each target. If the target has been marked as 'hit',
        render it with a visual feedback effect.
        """
        for t in targets:
            # Check if the target object has a 'hit' attribute set to True
            # We use getattr in case the Target class hasn't implemented .hit yet

            if t.hit:
                # Visual Feedback: Draw a bright white circle to simulate a flash
                pygame.draw.circle(
                    self.screen,
                    (255, 255, 255),  # Pure White flash
                    (int(t.x), int(t.y)),
                    t.size,
                )
            else:
                # Normal Rendering using the standard target color
                pygame.draw.circle(
                    self.screen, const.TARGET_COLOR, (int(t.x), int(t.y)), t.size
                )

    def draw_crosshair(self, x, y):
        """Renders the crosshair at the specified screen coordinates."""
        self.crosshair.draw(self.screen, x, y)

    def draw_bullets(self, bullets):
        """Iterates through active bullets and draws them as circles."""
        for b in bullets:
            pygame.draw.circle(
                self.screen, const.BULLET_COLOR, (int(b.x), int(b.y)), b.size
            )

    def draw_score(self, score):
        """
        Renders the current score to the top-left of the screen.
        """
        # 1. Create a text surface (text, antialias, color)
        score_str = f"Score: {score}"
        text_surface = self.font.render(score_str, True, (255, 255, 255))

        # 2. Draw (blit) the surface onto the screen at (x, y) coordinates
        self.screen.blit(text_surface, (20, 20))

    def present(self):
        """Updates the full display surface to the screen."""
        pygame.display.flip()

"""
Rendering system.
"""

from pathlib import Path

import pygame

import utils.constants as const
from rendering.crosshair import Crosshair as ch

SOUND_DIR = Path(__file__).resolve().parents[2] / "assets" / "sounds"


class Renderer:
    def __init__(self, screen):
        # Reference to the main Pygame display surface
        self.screen = screen
        # Instance of the Crosshair class for UI rendering
        self.crosshair = ch()

        # Initialize the font module and define the HUD text style
        pygame.font.init()
        self.font = pygame.font.SysFont("Arial", 32, bold=True)
        self.big_font = pygame.font.SysFont("Arial", 64, bold=True)

        # Load sound effects once; the Options menu toggles playback
        self.sound_enabled = const.ENABLE_SOUND
        self.shoot_sound = None
        self.hit_sound = None
        try:
            pygame.mixer.init()
            self.shoot_sound = pygame.mixer.Sound(str(SOUND_DIR / "shoot.wav"))
            self.hit_sound = pygame.mixer.Sound(str(SOUND_DIR / "hit.wav"))
        except (pygame.error, OSError):
            # Disable sounds if initialization fails
            self.shoot_sound = None
            self.hit_sound = None

    def set_sound_enabled(self, enabled):
        self.sound_enabled = enabled

    def play_shoot(self):
        """Triggers the shooting sound effect."""
        if self.sound_enabled and self.shoot_sound:
            self.shoot_sound.play()

    def play_hit(self):
        """Triggers the target impact sound effect."""
        if self.sound_enabled and self.hit_sound:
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
            color = const.FLASH_COLOR if t.hit else t.color
            pygame.draw.circle(self.screen, color, (int(t.x), int(t.y)), t.size)

    def draw_crosshair(self, x, y):
        """Renders the crosshair at the specified screen coordinates."""
        self.crosshair.draw(self.screen, x, y)

    def draw_bullets(self, bullets):
        """Iterates through active bullets and draws them as circles."""
        for b in bullets:
            pygame.draw.circle(
                self.screen, const.BULLET_COLOR, (int(b.x), int(b.y)), b.size
            )

    def _draw_text(self, text, font, y, center=False):
        surface = font.render(text, True, const.TEXT_COLOR)
        if center:
            self.screen.blit(
                surface, surface.get_rect(center=(const.SCREEN_WIDTH // 2, y))
            )
        else:
            self.screen.blit(surface, (20, y))

    def draw_hud(self, score, high_score, lives, ammo, combo):
        """Renders score, best score, lives, ammo and combo."""
        lives_text = "INF" if lives is None else lives
        self._draw_text(f"Score: {score}", self.font, 15)
        self._draw_text(f"Best: {high_score}  Lives: {lives_text}", self.font, 55)
        ammo_text = (
            "Ammo: INF"
            if ammo is None
            else f"Ammo: {ammo}/{const.MAG_SIZE}"
        )
        self._draw_text(
            f"{ammo_text}  (open palm to reload)",
            self.font,
            const.SCREEN_HEIGHT - 40,
        )
        if combo > 1:
            self._draw_text(
                f"Combo x{min(combo, const.MAX_COMBO)}",
                self.font,
                const.SCREEN_HEIGHT - 80,
            )

    def draw_paused(self):
        self._draw_text("PAUSED - show your hand", self.font, 280, center=True)

    def draw_game_over(self, score, high_score):
        self._draw_text("GAME OVER", self.big_font, 200, center=True)
        self._draw_text(
            f"Score: {score}   Best: {high_score}", self.font, 290, center=True
        )
        self._draw_text("Press SPACE to restart", self.font, 340, center=True)

    def draw_menu(self, screen, buttons, settings=None):
        if screen == "main":
            title = "GESTURE TARGET SHOOTER"
        elif screen == "lives":
            value = "INF" if settings and settings.lives is None else settings.lives
            title = f"Lives: {value}"
        else:
            title = "OPTIONS"
        self._draw_text(title, self.font if screen == "main" else self.big_font, 110, center=True)
        for b in buttons:
            fill = const.BUTTON_FILL_HOVER if b.hover else const.BUTTON_FILL
            pygame.draw.rect(self.screen, fill, b.rect)
            pygame.draw.rect(self.screen, const.BUTTON_BORDER, b.rect, 2)
            label = self.font.render(b.label, True, const.TEXT_COLOR)
            self.screen.blit(label, label.get_rect(center=b.rect.center))
        self._draw_text(
            "Point and pinch over a button to tap", self.font, const.SCREEN_HEIGHT - 50, center=True
        )

    def present(self):
        """Updates the full display surface to the screen."""
        pygame.display.flip()

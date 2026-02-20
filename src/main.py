"""
Application entry point.
"""

import pygame

import utils.constants as const
from game.bullet import Bullet
from game.game_state import GameState
from game.spawner import Spawner
from input.hand_tracker import HandTracker
from rendering.renderer import Renderer


def map_to_screen(nx, ny):
    """
    Map normalized hand coords to screen space.
    Note: (1.0 - nx) mirrors the camera input for a more natural feel.
    """
    cx = (nx) * const.SCREEN_WIDTH
    cy = ny * const.SCREEN_HEIGHT
    return cx, cy


def main():
    pygame.init()

    screen = pygame.display.set_mode((const.SCREEN_WIDTH, const.SCREEN_HEIGHT))
    pygame.display.set_caption("Hand-Tracked Target Shooter")

    clock = pygame.time.Clock()

    tracker = HandTracker()
    gameState = GameState()
    spawner = Spawner()
    game_renderer = Renderer(screen)

    prev_shoot = False
    running = True

    try:
        while running:
            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Calculate Delta Time (seconds since last frame)
            dt = clock.tick(60) / 1000.0

            # Process Hand Input
            input_state = tracker.get_input()

            # Handle Spawning
            new_target = spawner.update(dt)
            if new_target:
                gameState.add_target(new_target)

            # Update Game World Logic
            gameState.update(dt)

            # Rendering Phase
            game_renderer.clear()

            # Draw game objects
            game_renderer.draw_targets(gameState.targets)
            # Ensure your renderer has this method to see the shots!
            if hasattr(game_renderer, "draw_bullets"):
                game_renderer.draw_bullets(gameState.bullets)

            if input_state:
                cx, cy = map_to_screen(*input_state["aim"])
                shoot_now = input_state["shoot"]

                if shoot_now and not prev_shoot:
                    bullet = Bullet(cx, cy)
                    gameState.add_bullet(bullet)

                prev_shoot = shoot_now
                game_renderer.draw_crosshair(cx, cy)
            else:
                # Reset trigger state if hand is lost
                prev_shoot = False

            game_renderer.present()

    except KeyboardInterrupt:
        print("\nStopped by user...")
    finally:
        tracker.release()
        pygame.quit()


if __name__ == "__main__":
    main()

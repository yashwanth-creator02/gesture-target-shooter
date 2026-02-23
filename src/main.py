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
    """
    # Clamping the input between 0.0 and 1.0 to ensure hand coordinates stay within bounds
    nx = max(0.0, min(1.0, nx))
    ny = max(0.0, min(1.0, ny))
    # Scaling normalized MediaPipe values to the actual pixel dimensions of the window
    return nx * const.SCREEN_WIDTH, ny * const.SCREEN_HEIGHT


def main():
    # Initialize all imported pygame modules
    pygame.init()

    # Create the display window and set the title bar text
    screen = pygame.display.set_mode((const.SCREEN_WIDTH, const.SCREEN_HEIGHT))
    pygame.display.set_caption("Hand-Tracked Target Shooter")

    # The clock helps manage frame rate and calculate delta time
    clock = pygame.time.Clock()

    # Initialize the core components
    tracker = HandTracker()
    gameState = GameState()
    spawner = Spawner()
    game_renderer = Renderer(screen)

    # State variables to manage shooting logic and the game loop
    prev_shoot = False
    running = True

    try:
        while running:
            # Event handling: Check for window close or system events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Calculate Delta Time (seconds since last frame)
            # tick(60) limits the game to 60 FPS
            dt = clock.tick(60) / 1000.0

            # Process Hand Input: Capture frame and detect landmarks
            input_state = tracker.get_input()

            # Handle Spawning: Check if it's time to generate a new target
            new_target = spawner.update(dt)
            if new_target:
                gameState.add_target(new_target)

            # Update Game World Logic: Move entities and check for collisions
            hit_occurred = gameState.update(dt)
            if hit_occurred:
                game_renderer.play_hit()

            # Rendering Phase: Start with a clean slate
            game_renderer.clear()

            # Draw game objects: Render targets, bullets, and the UI
            game_renderer.draw_targets(gameState.targets)
            # Ensure your renderer has this method to see the shots!
            if hasattr(game_renderer, "draw_bullets"):
                game_renderer.draw_bullets(gameState.bullets)
            game_renderer.draw_score(gameState.score)

            # Handle User Input and Shooting Logic
            if input_state:
                cx, cy = map_to_screen(*input_state["aim"])
                shoot_now = input_state["shoot"]

                # "Rising Edge" Detection: Only fire a bullet when the pinch first happens
                # This prevents rapid-fire "machine gun" behavior from a single pinch
                if shoot_now and not prev_shoot:
                    bullet = Bullet(cx, cy)
                    gameState.add_bullet(bullet)

                    if hasattr(game_renderer, "play_shoot"):
                        game_renderer.play_shoot()

                # Update the previous state for the next frame's comparison
                prev_shoot = shoot_now
                game_renderer.draw_crosshair(cx, cy)
            else:
                # Reset trigger state if hand is lost to prevent firing when hand reappears
                prev_shoot = False

            # Swap buffers to display the newly rendered frame
            game_renderer.present()

    except KeyboardInterrupt:
        print("\nStopped by user...")
    finally:
        # Resource cleanup: shutdown camera and pygame modules
        tracker.release()
        pygame.quit()


if __name__ == "__main__":
    main()

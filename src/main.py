"""
Application entry point.
"""

import pygame

import utils.constants as const
from game.bullet import Bullet
from game.game_state import GameState
from game.spawner import Spawner
from input.hand_tracker import HandTracker
from input.mouse_tracker import MouseTracker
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

    # Initialize the core components; fall back to the mouse if there is no webcam
    try:
        tracker = HandTracker()
    except RuntimeError:
        tracker = MouseTracker()
        print("Webcam unavailable: using mouse fallback (left = shoot, right = reload).")
    gameState = GameState()
    spawner = Spawner()
    game_renderer = Renderer(screen)

    # State variables to manage shooting logic and the game loop
    prev_shoot = False
    ammo = const.MAG_SIZE
    hand_lost_time = 0.0
    running = True

    try:
        while running:
            # Event handling: Check for window close or system events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_SPACE and gameState.game_over:
                        gameState.reset()
                        spawner.reset()
                        ammo = const.MAG_SIZE
                        prev_shoot = False

            # Calculate Delta Time (seconds since last frame)
            # tick(60) limits the game to 60 FPS
            dt = clock.tick(60) / 1000.0

            # Process Hand Input: Capture frame and detect landmarks
            input_state = tracker.get_input()

            paused = False
            aim = None
            if input_state:
                hand_lost_time = 0.0
                aim = map_to_screen(*input_state["aim"])

                # Handle User Input and Shooting Logic
                if not gameState.game_over:
                    if input_state["reload"]:
                        ammo = const.MAG_SIZE

                    shoot_now = input_state["shoot"]
                    # "Rising Edge" Detection: Only fire a bullet when the pinch first happens
                    # This prevents rapid-fire "machine gun" behavior from a single pinch
                    if shoot_now and not prev_shoot and ammo > 0:
                        gameState.add_bullet(Bullet(*aim))
                        ammo -= 1
                        game_renderer.play_shoot()
                    prev_shoot = shoot_now
                else:
                    prev_shoot = False
            else:
                # Reset trigger state if hand is lost to prevent firing when hand reappears
                prev_shoot = False
                hand_lost_time += dt
                paused = hand_lost_time >= const.PAUSE_HAND_LOSS

            if not gameState.game_over and not paused:
                # Handle Spawning: Check if it's time to generate a new target
                new_target = spawner.update(dt, gameState.score)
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
            game_renderer.draw_bullets(gameState.bullets)
            if aim:
                game_renderer.draw_crosshair(*aim)
            game_renderer.draw_hud(
                gameState.score,
                gameState.high_score,
                gameState.lives,
                ammo,
                gameState.combo,
            )
            if gameState.game_over:
                game_renderer.draw_game_over(gameState.score, gameState.high_score)
            elif paused:
                game_renderer.draw_paused()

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

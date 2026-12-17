"""
Application entry point.
"""

import pygame

import utils.constants as const
from game.bullet import Bullet
from game.game_state import GameState
from game.settings import Settings
from game.spawner import Spawner
from input.hand_tracker import HandTracker
from input.mouse_tracker import MouseTracker
from rendering.menu import Menu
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


def start_run(gameState, spawner, settings):
    """Reset the world for a fresh run; returns the starting ammo count (None = infinite)."""
    gameState.reset(settings.lives)
    spawner.reset()
    return None if settings.infinite_ammo else const.MAG_SIZE


def show_screen(menu, name):
    """Keep the menu screen name in sync with the active screen."""
    menu.screen = name
    return name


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
    settings = Settings()
    gameState = GameState()
    spawner = Spawner()
    game_renderer = Renderer(screen)
    game_renderer.set_sound_enabled(settings.sound)
    menu = Menu()

    # "main"/"options" show the menu; "playing" runs the game
    active_screen = "main"
    prev_shoot = False
    ammo = None if settings.infinite_ammo else const.MAG_SIZE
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
                        if active_screen == "lives":
                            active_screen = show_screen(menu, "options")
                        elif active_screen == "options":
                            active_screen = show_screen(menu, "main")
                        else:
                            running = False
                    elif event.key == pygame.K_SPACE and active_screen == "playing" and gameState.game_over:
                        ammo = start_run(gameState, spawner, settings)
                        prev_shoot = False

            # Calculate Delta Time (seconds since last frame)
            # tick(60) limits the game to 60 FPS
            dt = clock.tick(60) / 1000.0

            # Process Hand Input: Capture frame and detect landmarks
            input_state = tracker.get_input()
            aim = map_to_screen(*input_state["aim"]) if input_state else None
            tap_now = False

            if input_state:
                hand_lost_time = 0.0
                shoot_now = input_state["shoot"]
                # "Rising Edge" Detection: one tap/fire per pinch
                tap_now = shoot_now and not prev_shoot
                prev_shoot = shoot_now
            else:
                # Reset trigger state if hand is lost to prevent firing when hand reappears
                prev_shoot = False
                hand_lost_time += dt

            paused = input_state is None and hand_lost_time >= const.PAUSE_HAND_LOSS

            if active_screen == "playing":
                if input_state and not gameState.game_over:
                    if input_state["reload"] and ammo is not None:
                        ammo = const.MAG_SIZE
                    if tap_now and (ammo is None or ammo > 0):
                        gameState.add_bullet(Bullet(*aim))
                        if ammo is not None:
                            ammo -= 1
                        game_renderer.play_shoot()

                if not gameState.game_over and not paused:
                    # Handle Spawning: Check if it's time to generate a new target
                    new_target = spawner.update(dt, gameState.score)
                    if new_target:
                        gameState.add_target(new_target)

                    # Update Game World Logic: Move entities and check for collisions
                    hit_occurred = gameState.update(dt)
                    if hit_occurred:
                        game_renderer.play_hit()
            else:
                # Menu screens: highlight the hovered button and tap it on pinch
                buttons = menu.buttons(settings)
                hovered = menu.hover(buttons, aim)
                if tap_now and hovered:
                    action = hovered.action
                    if action == "play":
                        active_screen = "playing"
                        ammo = start_run(gameState, spawner, settings)
                    elif action == "options":
                        active_screen = show_screen(menu, "options")
                    elif action == "lives":
                        active_screen = show_screen(menu, "lives")
                    elif action == "lives_up":
                        settings.lives_up()
                    elif action == "lives_down":
                        settings.lives_down()
                    elif action == "lives_inf":
                        settings.toggle_infinite_lives()
                    elif action == "ammo":
                        settings.toggle_infinite_ammo()
                    elif action == "sound":
                        settings.toggle_sound()
                        game_renderer.set_sound_enabled(settings.sound)
                    elif action == "back":
                        if active_screen == "lives":
                            active_screen = show_screen(menu, "options")
                        else:
                            active_screen = show_screen(menu, "main")
                    elif action == "quit":
                        running = False

            # Rendering Phase: Start with a clean slate
            game_renderer.clear()

            if active_screen == "playing":
                # Draw game objects: Render targets, bullets, and the UI
                game_renderer.draw_targets(gameState.targets)
                game_renderer.draw_bullets(gameState.bullets)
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
            else:
                game_renderer.draw_menu(menu.screen, buttons, settings)

            if aim:
                game_renderer.draw_crosshair(*aim)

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

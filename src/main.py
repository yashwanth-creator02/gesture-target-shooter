"""
Application entry point.
"""

import pygame

import utils.constants as const
from game.game_state import GameState
from game.spawner import Spawner
from input.hand_tracker import HandTracker
from rendering.renderer import Renderer


def map_to_screen(nx, ny):
    """
    Map normalized hand coords to screen space.
    """
    # TODO: convert using SCREEN_WIDTH / HEIGHT
    cx = nx * const.SCREEN_WIDTH
    cy = ny * const.SCREEN_HEIGHT
    return cx, cy


def main():
    # TODO: init pygame
    pygame.init()

    # TODO: create screen
    screen = pygame.display.set_mode((const.SCREEN_WIDTH, const.SCREEN_HEIGHT))

    # TODO: create clock
    clock = pygame.time.Clock()

    # TODO: init HandTracker
    tracker = HandTracker()

    # TODO: init GameState
    gameState = GameState()

    # TODO: init Spawner
    spawner = Spawner()

    # TODO: init Renderer
    game_renderer = Renderer(screen)

    running = True

    try:
        while running:
            # TODO: handle quit events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # --- START FRAME ---
            game_renderer.clear()

            # TODO: compute dt
            dt = clock.get_time() / 1000.0

            # TODO: get hand input
            input_state = tracker.get_input()

            # TODO: update spawner and maybe add target
            new_target = spawner.update(dt)
            if new_target:
                gameState.add_target(new_target)

            # TODO: update game state
            gameState.update(dt)

            # TODO: render everything
            game_renderer.draw_targets(gameState.targets)

            if input_state:
                # TODO: map aim to screen
                cx, cy = map_to_screen(input_state["aim"][0], input_state["aim"][1])

                # DRAW CROSSHAIR (Only if hand is visible)
                game_renderer.draw_crosshair(cx, cy)
            else:
                pass

            game_renderer.present()

            # Limit to 60 FPS
            clock.tick(60)

    except KeyboardInterrupt:
        print("\nStopped by user...")
    finally:
        # TODO: cleanup
        tracker.release()
        pygame.quit()


if __name__ == "__main__":
    main()

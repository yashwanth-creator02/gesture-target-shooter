import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import utils.constants as const
from game.bullet import Bullet
from game.game_state import GameState
from game.spawner import Spawner
from game.target import Target
from physics.motion import move_up
from utils.helpers import get_distance


class GameStateTest(unittest.TestCase):
    def test_bullet_catches_target_above_it(self):
        game = GameState()
        target = Target(400, 300)
        game.add_target(target)
        game.add_bullet(Bullet(400, 400))
        for _ in range(120):
            game.update(1 / 60)
        self.assertEqual(game.score, 1)
        self.assertTrue(target.hit)

    def test_bullet_misses_target_beside_it(self):
        game = GameState()
        game.add_target(Target(400, 300))
        game.add_bullet(Bullet(100, 400))
        hit = any(game.update(1 / 60) for _ in range(120))
        self.assertFalse(hit)
        self.assertEqual(game.score, 0)

    def test_one_bullet_scores_one_target(self):
        game = GameState()
        game.add_target(Target(400, 300))
        game.add_target(Target(400, 300))
        game.add_bullet(Bullet(400, 300))
        game.update(1 / 60)
        self.assertEqual(game.score, 1)

    def test_expired_entities_are_removed(self):
        game = GameState()
        game.add_target(Target(400, 0))
        game.add_bullet(Bullet(100, 0))
        for _ in range(240):
            game.update(1 / 60)
        self.assertEqual(game.targets, [])
        self.assertEqual(game.bullets, [])


class SpawnerTest(unittest.TestCase):
    def test_spawns_only_after_interval(self):
        spawner = Spawner()
        self.assertIsNone(spawner.update(const.SPAWN_RATE / 2))
        self.assertIsNotNone(spawner.update(const.SPAWN_RATE))

    def test_spawned_target_starts_below_screen(self):
        spawner = Spawner()
        target = spawner.update(const.SPAWN_RATE)
        self.assertEqual(target.y, const.SCREEN_HEIGHT + const.TARGET_RADIUS)


class MathTest(unittest.TestCase):
    def test_move_up_decreases_y(self):
        self.assertAlmostEqual(move_up(100, 200, 0.5), 0)

    def test_distance(self):
        self.assertAlmostEqual(get_distance(0, 0, 3, 4), 5)


if __name__ == "__main__":
    unittest.main()

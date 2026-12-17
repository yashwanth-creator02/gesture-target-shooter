import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import utils.constants as const
from game.bullet import Bullet
from game.game_state import GameState
from game.settings import Settings
from game.spawner import Spawner
from game.target import Target
from physics.motion import move_up
from utils.helpers import get_distance


class GameCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.high_score_path = Path(self._tmp.name) / "highscore.json"

    def tearDown(self):
        self._tmp.cleanup()

    def new_game(self):
        return GameState(self.high_score_path)


class GameStateTest(GameCase):
    def test_bullet_catches_target_above_it(self):
        game = self.new_game()
        target = Target(400, 300)
        game.add_target(target)
        game.add_bullet(Bullet(400, 400))
        for _ in range(120):
            game.update(1 / 60)
        self.assertEqual(game.score, 1)
        self.assertTrue(target.hit)

    def test_bullet_misses_target_beside_it(self):
        game = self.new_game()
        game.add_target(Target(400, 300))
        game.add_bullet(Bullet(100, 400))
        hit = any(game.update(1 / 60) for _ in range(120))
        self.assertFalse(hit)
        self.assertEqual(game.score, 0)

    def test_one_bullet_scores_one_target(self):
        game = self.new_game()
        game.add_target(Target(400, 300))
        game.add_target(Target(400, 300))
        game.add_bullet(Bullet(400, 300))
        game.update(1 / 60)
        self.assertEqual(game.score, 1)

    def test_expired_entities_are_removed(self):
        game = self.new_game()
        game.add_target(Target(400, 0))
        game.add_bullet(Bullet(100, 0))
        for _ in range(240):
            game.update(1 / 60)
        self.assertEqual(game.targets, [])
        self.assertEqual(game.bullets, [])

    def test_armored_target_needs_two_hits(self):
        game = self.new_game()
        target = Target(400, 100, "armored")
        game.add_target(target)
        game.add_bullet(Bullet(400, 100))
        game.update(1 / 60)
        self.assertEqual(game.score, 0)
        self.assertFalse(target.hit)
        game.add_bullet(Bullet(400, 100))
        game.update(1 / 60)
        self.assertEqual(game.score, 1)
        self.assertTrue(target.hit)

    def test_escaped_target_costs_a_life(self):
        game = self.new_game()
        game.add_target(Target(400, -100))
        game.update(1 / 60)
        self.assertEqual(game.lives, const.START_LIVES - 1)

    def test_losing_all_lives_ends_the_game(self):
        game = self.new_game()
        for _ in range(const.START_LIVES):
            game.add_target(Target(400, -100))
            game.update(1 / 60)
        self.assertTrue(game.game_over)
        self.assertEqual(game.lives, 0)

    def test_combo_multiplies_quick_kills(self):
        game = self.new_game()
        game.add_target(Target(400, 300))
        game.add_bullet(Bullet(400, 300))
        game.update(1 / 60)
        game.add_target(Target(400, 300))
        game.add_bullet(Bullet(400, 300))
        game.update(1 / 60)
        self.assertEqual(game.score, 1 + 2)

    def test_reset_clears_run_but_keeps_high_score(self):
        game = self.new_game()
        game.add_target(Target(400, 300))
        game.add_bullet(Bullet(400, 300))
        game.update(1 / 60)
        game.add_target(Target(400, 0))
        game.update(1 / 60)
        game.reset()
        self.assertEqual(game.score, 0)
        self.assertEqual(game.lives, const.START_LIVES)
        self.assertFalse(game.game_over)
        self.assertEqual(game.high_score, 1)

    def test_high_score_persists_between_sessions(self):
        game = self.new_game()
        game.add_target(Target(400, 300))
        game.add_bullet(Bullet(400, 300))
        game.update(1 / 60)
        self.assertEqual(self.new_game().high_score, 1)


class TargetTest(unittest.TestCase):
    def test_zigzag_changes_x(self):
        target = Target(400, 500, "zigzag")
        for _ in range(10):
            target.update(1 / 60)
        self.assertNotEqual(target.x, 400)

    def test_zigzag_stays_on_screen(self):
        target = Target(5, 500, "zigzag")
        for _ in range(200):
            target.update(1 / 60)
        self.assertGreaterEqual(target.x, target.size)
        self.assertLessEqual(target.x, const.SCREEN_WIDTH - target.size)


class SpawnerTest(unittest.TestCase):
    def test_spawns_only_after_interval(self):
        spawner = Spawner()
        self.assertIsNone(spawner.update(const.SPAWN_RATE / 2))
        self.assertIsNotNone(spawner.update(const.SPAWN_RATE))

    def test_spawned_target_starts_below_screen(self):
        spawner = Spawner()
        target = spawner.update(const.SPAWN_RATE)
        self.assertEqual(target.y, const.SCREEN_HEIGHT + const.TARGET_RADIUS)

    def test_higher_score_spawns_faster(self):
        slow = Spawner()
        fast = Spawner()
        self.assertIsNotNone(fast.update(const.MIN_SPAWN_RATE, score=1000))
        self.assertIsNone(slow.update(const.MIN_SPAWN_RATE * 0.9))


class SettingsTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.path = Path(self._tmp.name) / "settings.json"

    def tearDown(self):
        self._tmp.cleanup()

    def test_defaults(self):
        settings = Settings(self.path)
        self.assertEqual(settings.lives, const.START_LIVES)
        self.assertTrue(settings.sound)

    def test_lives_step_and_clamp(self):
        settings = Settings(self.path)
        settings.lives_up()
        self.assertEqual(settings.lives, const.START_LIVES + 1)
        for _ in range(10):
            settings.lives_up()
        self.assertEqual(settings.lives, const.MAX_LIVES)
        for _ in range(10):
            settings.lives_down()
        self.assertEqual(settings.lives, const.MIN_LIVES)

    def test_infinite_lives_toggle(self):
        settings = Settings(self.path)
        settings.toggle_infinite_lives()
        self.assertIsNone(settings.lives)
        settings.lives_up()
        self.assertEqual(settings.lives, const.MIN_LIVES)
        settings.toggle_infinite_lives()
        self.assertIsNone(settings.lives)
        settings.toggle_infinite_lives()
        self.assertEqual(settings.lives, const.START_LIVES)

    def test_settings_persist(self):
        settings = Settings(self.path)
        settings.toggle_infinite_lives()
        settings.toggle_sound()
        settings.toggle_infinite_ammo()
        loaded = Settings(self.path)
        self.assertIsNone(loaded.lives)
        self.assertEqual(loaded.sound, settings.sound)
        self.assertTrue(loaded.infinite_ammo)

    def test_reset_uses_selected_lives(self):
        game = GameState(self.path.parent / "highscore.json")
        game.reset(5)
        self.assertEqual(game.lives, 5)

    def test_infinite_lives_never_game_over(self):
        game = GameState(self.path.parent / "highscore.json")
        game.reset(None)
        for _ in range(10):
            game.add_target(Target(400, -100))
            game.update(1 / 60)
        self.assertIsNone(game.lives)
        self.assertFalse(game.game_over)


class MathTest(unittest.TestCase):
    def test_move_up_decreases_y(self):
        self.assertAlmostEqual(move_up(100, 200, 0.5), 0)

    def test_distance(self):
        self.assertAlmostEqual(get_distance(0, 0, 3, 4), 5)


if __name__ == "__main__":
    unittest.main()

"""
GameState Management.
Responsible for tracking entities, handling physics updates, and resolving collisions.
"""

import json
from pathlib import Path

import utils.constants as const
import utils.helpers as help

HIGH_SCORE_PATH = Path(__file__).resolve().parents[2] / "highscore.json"


class GameState:
    """
    Manages the lifecycle and interactions of all game entities (bullets and targets).
    """

    def __init__(self, high_score_path=None):
        """
        Initialize the game session with empty entity lists and a zeroed score.
        """
        self.high_score_path = Path(high_score_path) if high_score_path else HIGH_SCORE_PATH
        self.high_score = self._load_high_score()
        self.reset()

    def reset(self, lives=const.START_LIVES):
        """Start a fresh run; the high score survives."""
        self.targets = []
        self.bullets = []
        self.score = 0
        self.lives = lives
        self.combo = 0
        self.last_hit_time = -const.COMBO_WINDOW
        self.time = 0.0
        self.game_over = False

    def _load_high_score(self):
        try:
            return int(json.loads(self.high_score_path.read_text()))
        except (OSError, ValueError):
            return 0

    def _save_high_score(self):
        try:
            self.high_score_path.write_text(str(self.high_score))
        except OSError:
            pass

    def add_target(self, target):
        """Adds a target object to the tracking list if it exists."""
        if target:
            self.targets.append(target)

    def add_bullet(self, bullet):
        """Adds a bullet object to the tracking list if it exists."""
        if bullet:
            self.bullets.append(bullet)

    def update(self, dt):
        """
        Main logic loop: Processes movement, detects hits, and removes expired objects.

        Args:
            dt (float): Delta time for frame-independent physics.

        Returns:
            bool: True if at least one collision occurred during this update.
        """
        self.time += dt

        # 1. Update Positions
        # Run the internal physics/movement logic for every active entity
        for tar in self.targets:
            tar.update(dt)
        for b in self.bullets:
            b.update(dt)

        # 2. Collision Detection (Bullet vs Target)
        # Using a set for hit_bullets ensures O(1) lookup during the cleanup phase
        hit_bullets = set()
        hit_occurred = False

        for b in self.bullets:
            for t in self.targets:
                # Skip targets that are already in their "hit" state/animation
                if t.hit:
                    continue

                # Circle-based collision detection using Euclidean distance
                dist = help.get_distance(b.x, b.y, t.x, t.y)
                if dist < (b.size + t.size):
                    hit_bullets.add(b)  # Mark bullet for removal
                    hit_occurred = True
                    if t.on_hit():
                        # Consecutive kills inside the combo window multiply the score
                        if self.time - self.last_hit_time <= const.COMBO_WINDOW:
                            self.combo += 1
                        else:
                            self.combo = 1
                        self.last_hit_time = self.time
                        self.score += min(self.combo, const.MAX_COMBO)
                    break  # One bullet can only hit one target

        # 3. Escaped targets cost a life (None lives means infinite)
        escaped = sum(1 for t in self.targets if not t.hit and t.is_off_screen())
        if escaped and self.lives is not None:
            self.lives = max(0, self.lives - escaped)
            if self.lives == 0:
                self.game_over = True

        # Targets are kept if:
        # - They haven't been hit yet
        # - OR they ARE hit but their 'death' animation/timer is still active
        # - AND they haven't drifted off the screen boundaries
        self.targets = [
            t
            for t in self.targets
            if (not t.hit or t.hit_timer > 0) and not t.is_off_screen()
        ]

        # Bullets are kept if:
        # - They didn't collide with anything this frame
        # - AND they are still within the playable screen area
        self.bullets = [
            b for b in self.bullets if b not in hit_bullets and not b.is_off_screen()
        ]

        if self.score > self.high_score:
            self.high_score = self.score
            self._save_high_score()

        return hit_occurred

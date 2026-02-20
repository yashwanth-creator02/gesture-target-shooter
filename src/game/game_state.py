"""
Holds current game state.
"""

import utils.helpers as help


class GameState:
    def __init__(self):
        self.targets = []
        self.bullets = []
        self.score = 0

    def add_target(self, target):
        if target:
            self.targets.append(target)

    def add_bullet(self, bullet):
        if bullet:
            self.bullets.append(bullet)

    def update(self, dt):
        """
        Processes movement, detects hits, and removes off-screen objects.
        """
        # 1. Update Positions
        for tar in self.targets:
            tar.update(dt)
        for b in self.bullets:
            b.update(dt)

        # 2. Collision Detection (Bullet vs Target)
        # We use sets to track which objects to destroy
        hit_bullets = set()

        hit_occurred = False

        for b in self.bullets:
            for t in self.targets:
                if t.hit:
                    continue

                dist = help.get_distance(b.x, b.y, t.x, t.y)
                if dist < (b.size + t.size):
                    t.on_hit()
                    hit_bullets.add(b)
                    self.score += 1
                    hit_occurred = True

        # 3. Filter and Cleanup
        # Keep targets if they are not hit OR if they are hit but timer > 0
        self.targets = [
            t
            for t in self.targets
            if (not t.hit or t.hit_timer > 0) and not t.is_off_screen()
        ]

        self.bullets = [
            b for b in self.bullets if b not in hit_bullets and not b.is_off_screen()
        ]
        return hit_occurred

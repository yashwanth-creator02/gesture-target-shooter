"""
Holds current game state.
"""

import utils.helpers as help


class GameState:
    def __init__(self):
        self.targets = []
        self.bullets = []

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
        hit_targets = set()
        hit_bullets = set()

        for b in self.bullets:
            for t in self.targets:
                # Calculate distance between bullet center and target center
                dist = help.get_distance(b.x, b.y, t.x, t.y)

                # Collision occurs if distance is less than sum of radii
                if dist < (b.size + t.size):
                    t.hit = True
                    hit_targets.add(t)
                    hit_bullets.add(b)
        # 3. Filter and Cleanup
        # We keep objects ONLY if they weren't hit AND aren't off-screen
        self.targets = [
            t for t in self.targets if t not in hit_targets and not t.is_off_screen()
        ]

        self.bullets = [
            b for b in self.bullets if b not in hit_bullets and not b.is_off_screen()
        ]

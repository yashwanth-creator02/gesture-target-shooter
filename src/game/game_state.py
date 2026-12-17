"""
GameState Management.
Responsible for tracking entities, handling physics updates, and resolving collisions.
"""

import utils.helpers as help


class GameState:
    """
    Manages the lifecycle and interactions of all game entities (bullets and targets).
    """

    def __init__(self):
        """
        Initialize the game session with empty entity lists and a zeroed score.
        """
        self.targets = []
        self.bullets = []
        self.score = 0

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
                    t.on_hit()  # Trigger target's hit logic (e.g., sound, state change)
                    hit_bullets.add(b)  # Mark bullet for removal
                    self.score += 1  # Increment global game score
                    hit_occurred = True
                    break  # One bullet can only score one target

        # 3. Filter and Cleanup
        # List comprehension is used here for efficient, in-place filtering.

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

        return hit_occurred

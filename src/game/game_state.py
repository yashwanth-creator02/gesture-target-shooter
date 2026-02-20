"""
Holds current game state.
"""


class GameState:
    def __init__(self):
        self.targets = []

    def add_target(self, target):
        # TODO: append target
        self.targets.append(target)

    def update(self, dt):
        """
        Update all game entities.
        """
        # TODO: update targets
        # TODO: remove off-screen targets
        for tar in self.targets:
            tar.update(dt)

        self.targets = [t for t in self.targets if not t.is_off_screen()]

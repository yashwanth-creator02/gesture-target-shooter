"""
User settings persisted between runs.
"""

import json
from pathlib import Path

import utils.constants as const

SETTINGS_PATH = Path(__file__).resolve().parents[2] / "settings.json"


class Settings:
    def __init__(self, path=None):
        self.path = Path(path) if path else SETTINGS_PATH
        self.lives = const.START_LIVES
        self.sound = const.ENABLE_SOUND
        self.load()

    def load(self):
        try:
            data = json.loads(self.path.read_text())
        except (OSError, ValueError):
            return
        if isinstance(data.get("lives"), int):
            self.lives = max(const.MIN_LIVES, min(const.MAX_LIVES, data["lives"]))
        if isinstance(data.get("sound"), bool):
            self.sound = data["sound"]

    def save(self):
        try:
            self.path.write_text(json.dumps({"lives": self.lives, "sound": self.sound}))
        except OSError:
            pass

    def cycle_lives(self):
        self.lives = self.lives + 1 if self.lives < const.MAX_LIVES else const.MIN_LIVES
        self.save()

    def toggle_sound(self):
        self.sound = not self.sound
        self.save()

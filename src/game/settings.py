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
        self.lives = const.START_LIVES  # int or None (infinite)
        self.sound = const.ENABLE_SOUND
        self.infinite_ammo = False
        self.load()

    def load(self):
        try:
            data = json.loads(self.path.read_text())
        except (OSError, ValueError):
            return
        if data.get("lives") == "inf":
            self.lives = None
        elif isinstance(data.get("lives"), int):
            self.lives = max(const.MIN_LIVES, min(const.MAX_LIVES, data["lives"]))
        if isinstance(data.get("sound"), bool):
            self.sound = data["sound"]
        if isinstance(data.get("infinite_ammo"), bool):
            self.infinite_ammo = data["infinite_ammo"]

    def save(self):
        try:
            data = {
                "lives": "inf" if self.lives is None else self.lives,
                "sound": self.sound,
                "infinite_ammo": self.infinite_ammo,
            }
            self.path.write_text(json.dumps(data))
        except OSError:
            pass

    def set_lives(self, value):
        if value is not None:
            value = max(const.MIN_LIVES, min(const.MAX_LIVES, value))
        self.lives = value
        self.save()

    def lives_up(self):
        self.set_lives(const.MIN_LIVES if self.lives is None else self.lives + 1)

    def lives_down(self):
        self.set_lives(const.MIN_LIVES if self.lives is None else self.lives - 1)

    def toggle_infinite_lives(self):
        self.set_lives(None if self.lives is not None else const.START_LIVES)

    def toggle_sound(self):
        self.sound = not self.sound
        self.save()

    def toggle_infinite_ammo(self):
        self.infinite_ammo = not self.infinite_ammo
        self.save()

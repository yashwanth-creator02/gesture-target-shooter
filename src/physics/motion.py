"""
Moves an object upward in screen space (negative Y direction).
"""


def move_up(y, speed, dt):
    """
    Move an object upward based on speed and delta time.
    """
    y -= speed * dt
    return y

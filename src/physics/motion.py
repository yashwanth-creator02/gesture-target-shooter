"""
Pure motion math.
"""


def move_up(y, speed, dt):
    """
    Move an object upward based on speed and delta time.
    """
    # TODO: implement upward motion
    y -= speed * dt
    return y

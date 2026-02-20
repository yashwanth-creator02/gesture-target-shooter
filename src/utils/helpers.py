"""
gets distance between target and bullet
"""


def get_distance(x1, y1, x2, y2):
    x_d = x1 - x2
    y_d = y1 - y2
    dist = ((x_d**2) + (y_d**2)) ** 0.5
    return dist

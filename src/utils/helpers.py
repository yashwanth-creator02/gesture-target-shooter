"""
gets distance between target and bullet
"""


def get_distance(x1, y1, x2, y2):
    # Calculate the difference between the x-coordinates (horizontal leg)
    x_d = x1 - x2
    # Calculate the difference between the y-coordinates (vertical leg)
    y_d = y1 - y2
    # Apply the Pythagorean theorem: distance = sqrt(a² + b²)
    # This represents the straight-line (Euclidean) distance between the two points
    dist = ((x_d**2) + (y_d**2)) ** 0.5
    return dist

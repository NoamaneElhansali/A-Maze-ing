from enum import IntFlag


class Wall(IntFlag):
    """Wall flags for maze cells. Combine with bitwise ops (e.g., LEFT | RIGHT = 5)."""
    LEFT   = 1  # 0001
    BOTTOM = 2  # 0010
    RIGHT  = 4  # 0100
    TOP    = 8  # 1000

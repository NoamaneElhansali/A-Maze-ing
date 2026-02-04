from enum import IntFlag


class Wall(IntFlag):
    """Wall flags for maze cells. Combine with bitwise ops
    (e.g., LEFT | RIGHT = 5)."""
    LEFT = 1  # 0001
    BOTTOM = 2  # 0010
    RIGHT = 4  # 0100
    TOP = 8  # 1000


class Flags(IntFlag):
    ON_DISPLAY_MAZE = 1
    OFF_DISPLAY_MAZE = 2
    DRAW_SOLVE = 3
    SHOW_PATTERN = 4
    GENERATE_MAZE = 5
    RESET_MAZE = 6
    CLEAR = 7

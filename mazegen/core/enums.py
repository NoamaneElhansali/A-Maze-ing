"""Enumeration module for maze wall and display flags.

This module defines IntFlag enumerations for representing cell walls
and display state flags used throughout the maze application.
"""

from enum import IntFlag


class Wall(IntFlag):
    """Wall flags for maze cells using bitmask representation.

    Each wall is represented by a single bit, allowing combinations
    using bitwise operations (e.g., LEFT | RIGHT = 5).

    Attributes:
        LEFT: Left wall flag (bit 0, value 1).
        BOTTOM: Bottom wall flag (bit 1, value 2).
        RIGHT: Right wall flag (bit 2, value 4).
        TOP: Top wall flag (bit 3, value 8).
    """

    LEFT = 1
    BOTTOM = 2
    RIGHT = 4
    TOP = 8


class Flags(IntFlag):
    """Display state flags for maze rendering control.

    Used to control the display behavior during maze generation,
    solving, and rendering phases.

    Attributes:
        ON_DISPLAY_MAZE: Enable maze display mode.
        OFF_DISPLAY_MAZE: Disable maze display mode.
        DRAW_SOLVE: Trigger solution path rendering.
        SHOW_PATTERN: Display the central pattern.
        GENERATE_MAZE: Trigger maze generation.
        RESET_MAZE: Reset maze to initial state.
        CLEAR: Clear the display.
    """

    ON_DISPLAY_MAZE = 1
    OFF_DISPLAY_MAZE = 2
    DRAW_SOLVE = 3
    SHOW_PATTERN = 4
    GENERATE_MAZE = 5
    RESET_MAZE = 6
    CLEAR = 7

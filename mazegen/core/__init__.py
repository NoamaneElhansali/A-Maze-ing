"""Core module for maze data structures.

This module provides the fundamental building blocks for maze representation.

Classes:
    Cell: Represents a single cell in the maze grid.
    Wall: IntFlag enum for wall direction bitmasks.
    Flags: IntFlag enum for display state control.
    Matrix: 2D grid management for maze cells.
"""

from .Cell import Cell
from .enums import Wall, Flags
from .matrix import Matrix


__all__ = [
    "Cell",
    "Wall",
    "Matrix",
    "Flags"
]

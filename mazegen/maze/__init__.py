"""Maze module for maze management and lifecycle.

This module provides the main maze class and manager for
coordinating maze generation, solving, and display.

Classes:
    Maze: Core maze data structure with generation and solving.
    MazeManager: Main application manager handling CLI and display.
"""

from .maze import Maze
from .MazeManager import MazeManager


__all__ = [
    "Maze",
    "MazeManager",
]

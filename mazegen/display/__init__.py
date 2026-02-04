"""Display module for maze visualization.

This module provides curses-based terminal visualization for maze
generation and solving with real-time animation.

Classes:
    Display: Main display controller managing all rendering.
    MazeRenderer: Renders the maze grid with colored walls.
    GenerationMaze: Handles maze generation visualization.
    InputController: Processes keyboard input.
    SolveRenderer: Visualizes the solution path.
    StatusPanel: Displays status information.
"""

from .render_maze import Display
from .MazeRenderer import MazeRenderer
from .GenerationMaze import GenerationMaze
from .InputController import InputController
from .SolveRenderer import SolveRenderer
from .StatusPanel import StatusPanel


__all__ = [
    "Display",
    "MazeRenderer",
    "GenerationMaze",
    "InputController",
    "SolveRenderer",
    "StatusPanel",
]

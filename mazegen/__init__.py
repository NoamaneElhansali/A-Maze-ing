"""Mazegen package for maze generation and solving.

This package provides a complete maze generation and solving system
with real-time visualization using curses.

Modules:
    algorithms: Maze generation (DFS, Prim's) and solving (BFS) algorithms.
    core: Core data structures (Cell, Matrix, Wall flags).
    display: Terminal-based visualization using curses.
    input_output: Configuration parsing and file output.
    maze: Main maze management classes.
"""

__version__ = "1.0.0"
from .maze import (
    Maze,
    MazeManager
)
from .algorithms import (
    Bfs,
    Dfs,
    PrimAlgo
)
from .core import (
    Flags,
    Cell,
    Wall,
    Matrix
)
from .display import (
    Display,
    MazeRenderer,
    GenerationMaze,
    InputController,
    SolveRenderer,
    StatusPanel
)
from .input_output import (
    ConfigParse,
    CheckConfig,
    maze_info
)


__all__ = [
    "MazeManager",
    "Flags",
    "Maze",
    "Bfs",
    "Dfs",
    "PrimAlgo",
    "Cell",
    "Wall",
    "Matrix",
    "Display",
    "MazeRenderer",
    "GenerationMaze",
    "InputController",
    "SolveRenderer",
    "StatusPanel",
    "ConfigParse",
    "CheckConfig",
    "maze_info",
]

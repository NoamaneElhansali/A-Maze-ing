"""Algorithms module for maze generation and solving.

This module provides algorithms for generating and solving mazes.

Classes:
    Bfs: Breadth-First Search algorithm for maze solving.
    Dfs: Depth-First Search algorithm for maze generation.
    PrimAlgo: Prim's algorithm for maze generation.
"""

from .bfs import Bfs
from .dfs import Dfs
from .PrimAlgo import PrimAlgo


__all__ = [
    "Bfs",
    "Dfs",
    "PrimAlgo"
]

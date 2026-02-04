"""Depth-First Search (DFS) maze generation algorithm.

This module implements the DFS algorithm for generating mazes using
a recursive backtracking approach.
"""

import time
from mazegen.core import Wall
from typing import Any


class Dfs:
    """Depth-First Search maze generator.

    This class implements the DFS algorithm to generate mazes by recursively
    visiting cells and removing walls between them.

    Attributes:
        maze: The maze object containing configuration and grid data.
        cell: Reference to the maze's cell matrix.
    """

    def __init__(self, maze: Any) -> None:
        """Initialize the DFS maze generator.

        Args:
            maze: The maze object containing the matrix and configuration.
        """
        self.maze = maze
        self.cell = self.maze.matrix

    def checker(self, x: int, y: int) -> bool:
        """Check if the given coordinates are within maze bounds.

        Args:
            x: The row index to check.
            y: The column index to check.

        Returns:
            True if coordinates are valid, False otherwise.
        """
        return x >= 0 <= y and x < self.maze.rows and y < self.maze.cols

    def valid_diraction(
            self, neighbors: dict[str, int], x: int, y: int,
            perfect: str) -> None:
        """Determine valid neighboring directions for maze generation.

        Evaluates each cardinal direction and marks valid neighbors that
        can be visited during maze generation.

        Args:
            neighbors: Dictionary to store valid directions (1 for valid).
            x: Current row position.
            y: Current column position.
            perfect: Flag indicating if maze should be perfect (no loops).
        """
        directions = {
            "top": (-1, 0),
            "right": (0, 1),
            "bottom": (1, 0),
            "left": (0, -1),
        }

        for direction, (i, j) in directions.items():
            dx = i + x
            dy = j + y
            condition = self.checker(dx, dy)

            if perfect:
                add_dir = condition and not self.cell[dx][dy].visited
            else:
                if self.maze.seed.random() < 0.07:
                    add_dir = condition and not self.cell[dx][dy].in_pattern
                else:
                    add_dir = condition and not self.cell[dx][dy].visited

            if add_dir:
                neighbors[direction] = 1

    def generate(self, x: int = 0, y: int = 0) -> None:
        """Recursively generate the maze starting from given coordinates.

        Uses depth-first search with backtracking to visit cells and
        remove walls, creating a maze path.

        Args:
            x: Starting row position. Defaults to 0.
            y: Starting column position. Defaults to 0.
        """
        if x < 0 or x >= self.maze.rows or y < 0 or y >= self.maze.cols:
            return

        if self.cell[x][y].visited:
            return

        self.cell[x][y].visited = True

        neighbors = {
            "top": 0,
            "right": 0,
            "bottom": 0,
            "left": 0
        }

        self.valid_diraction(neighbors, x, y, self.maze.perfect)

        directions = [
            direction for direction, value in neighbors.items() if value == 1
            ]
        self.maze.seed.shuffle(directions)

        for direction in directions:
            self.update_walls(direction, x, y, self.maze.perfect)

    def update_walls(
            self, direction: str, x: int, y: int, perfect: str) -> None:
        """Update walls between current cell and neighbor in given direction.

        Removes walls between the current cell and its neighbor, then
        recursively continues maze generation.

        Args:
            direction: The direction to move ("top", "right", "bottom",
              "left").
            x: Current row position.
            y: Current column position.
            perfect: Flag indicating if maze should be perfect (no loops).
        """
        directions: dict[str, list[Any]] = {
            "top": [(-1, 0), Wall.TOP, Wall.BOTTOM],
            "right": [(0, 1), Wall.RIGHT, Wall.LEFT],
            "bottom": [(1, 0), Wall.BOTTOM, Wall.TOP],
            "left": [(0, -1), Wall.LEFT, Wall.RIGHT]
        }
        for way, (location, wall, opposite) in directions.items():
            dx = x + location[0]
            dy = y + location[1]

            if perfect:
                res = way == direction and not self.cell[dx][dy].visited
            else:
                if self.maze.seed.random() < 0.07:
                    res = way == direction and not self.cell[dx][dy].in_pattern
                else:
                    res = way == direction and not self.cell[dx][dy].visited

            if res:
                self.cell[x][y].remove_wall(wall)
                self.cell[dx][dy].remove_wall(opposite)
                self.maze.draw_grid(self.cell)
                time.sleep(0.01)
                self.generate(dx, dy)

    def generate_dfs(self) -> None:
        """Start the DFS maze generation process.

        Entry point for maze generation, begins from the default
        starting position (0, 0).
        """
        self.generate()

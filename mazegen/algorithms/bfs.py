"""Breadth-First Search (BFS) maze solving algorithm.

This module implements the BFS algorithm for finding the shortest path
through a maze from entry to exit.
"""

from mazegen.core import Wall
from typing import Any


class Bfs:
    """Breadth-First Search maze solver.

    This class implements the BFS algorithm to find the shortest path
    through a maze by exploring all neighbors at the current depth
    before moving to the next level.

    Attributes:
        maze: The maze object containing configuration and grid data.
        cell: Reference to the maze's cell matrix.
    """

    def __init__(self, maze: Any) -> None:
        """Initialize the BFS maze solver.

        Args:
            maze: The maze object containing the matrix and configuration.
        """
        self.maze = maze
        self.cell = self.maze.matrix

    def set_directions(self, cur: tuple[int, int], visited: set[int],
                       parent: dict[Any, Any]) -> list[Any]:
        """Find valid neighboring cells that can be visited.

        Examines all four cardinal directions from the current cell and
        returns neighbors that are accessible (no wall blocking) and
        not yet visited.

        Args:
            cur: Current cell position as (row, column) tuple.
            visited: Set of already visited cell locations.
            parent: Dictionary mapping each cell to its parent in the path.

        Returns:
            List of valid neighbor cell locations that can be visited.
        """
        data: dict[Any, Any] = {
            "top": [(-1, 0), Wall.BOTTOM],
            "right": [(0, 1), Wall.LEFT],
            "bottom": [(1, 0), Wall.TOP],
            "left": [(0, -1), Wall.RIGHT]
        }

        directions = []
        x, y = cur

        for (direction, wall) in data.values():
            dx = x + direction[0]
            dy = y + direction[1]

            if (0 <= dx < self.maze.rows and 0 <= dy < self.maze.cols):
                if (not self.cell[dx][dy].has_wall(wall) and
                        self.cell[dx][dy].location not in visited):
                    directions.append(self.cell[dx][dy].location)
                    parent[self.cell[dx][dy].location] = cur
                    visited.add(self.cell[dx][dy].location)

        return directions

    def solve(self) -> str:
        """Solve the maze using BFS and return the solution path.

        Performs breadth-first search from the maze entry to the exit,
        reconstructs the shortest path, and triggers visualization.

        Returns:
            String representation of the path using cardinal directions
            (N, S, E, W).
        """
        parent: dict[Any, Any] = {}
        queue: list[tuple[int, int]] = []
        visited = set()
        visited.add(self.maze.entry)
        queue.append(self.maze.entry)

        while queue:
            cur = queue.pop(0)
            if cur == self.maze.exit:
                break
            for neighbor in self.set_directions(cur, visited, parent):
                queue.append(neighbor)

        path = []
        path.append(cur)
        while True:
            path.insert(0, parent[cur])
            cur = parent[cur]
            if cur == self.maze.entry:
                break
        self.maze.draw_solve(path)
        path_output: str = self.make_path(path)
        return path_output

    def make_path(self, path: list[tuple[int, int]]) -> str:
        """Convert a path of coordinates to directional string.

        Translates a list of cell coordinates into a string of cardinal
        directions representing the movement between cells.

        Args:
            path: List of (row, column) tuples representing the solution path.

        Returns:
            String of directions where N=North, S=South, E=East, W=West.
        """
        way = ""
        x, y = path[0]
        for p in path:
            i, j = p
            if i > x:
                way += "S"
                x = i
            elif i < x:
                way += "N"
                x = i
            elif j > y:
                way += "W"
                y = j
            elif j < y:
                way += "E"
                y = j
        return way

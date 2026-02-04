"""Cell module for maze grid representation.

This module defines the Cell class which represents a single cell
in the maze grid with wall and state management.
"""

from .enums import Wall


class Cell:
    """Represents a single cell in the maze grid.

    Each cell tracks its position, visited state, walls, and rendering
    properties using a bitmask for efficient wall management.

    Attributes:
        location: Tuple (x, y) representing cell position in the grid.
        visited: Boolean indicating if cell has been visited during generation.
        paint: Boolean for rendering/highlighting the cell.
        in_pattern: Boolean indicating if cell is part of a predefined pattern.
    """

    def __init__(self, x: int, y: int) -> None:
        """Initialize a cell at the given position.

        Args:
            x: The row index of the cell.
            y: The column index of the cell.
        """
        self.location = (x, y)
        self.visited = False
        self._walls = 15
        self.paint = False
        self.in_pattern = False

    def remove_wall(self, wall: Wall) -> None:
        """Remove a wall from the cell.

        Args:
            wall: The wall to remove (from Wall enum).
        """
        if wall in Wall:
            self._walls &= ~wall

    def add_wall(self, wall: Wall) -> None:
        """Add a wall to the cell.

        Args:
            wall: The wall to add (from Wall enum).
        """
        if wall in Wall:
            self._walls |= wall

    def has_wall(self, wall: Wall) -> bool:
        """Check if the cell has a specific wall.

        Args:
            wall: The wall to check (from Wall enum).

        Returns:
            True if the wall exists, False otherwise.
        """
        return bool((self._walls & wall) != 0)

    def get_walls(self) -> int:
        """Return the wall bitmask.

        Returns:
            Integer bitmask (0-15) representing wall configuration.
        """
        return self._walls

    def seen(self, v: bool) -> None:
        """Mark cell as visited or unvisited.

        Args:
            v: True to mark as visited, False for unvisited.
        """
        self.visited = v

    def color(self) -> bool:
        """Return paint status for rendering.

        Returns:
            True if cell should be painted/highlighted.
        """
        return self.paint

"""Matrix module for maze grid management.

This module provides the Matrix class for creating and managing
the 2D grid of cells that forms the maze structure.
"""

from .Cell import Cell
from typing import Any
from mazegen.input_output import CheckConfig
import sys


class Matrix:
    """Manages the 2D grid of Cell objects for the maze.

    Handles creation, initialization, and manipulation of the cell grid
    including pattern placement and entry/exit validation.

    Attributes:
        rows: Number of rows in the matrix.
        cols: Number of columns in the matrix.
        data: Configuration data containing maze settings.
    """

    def __init__(self, cols: int, rows: int, data: CheckConfig) -> None:
        """Initialize the matrix with given dimensions.

        Args:
            cols: Number of columns for the maze grid.
            rows: Number of rows for the maze grid.
            data: Configuration object with maze settings.
        """
        self._matrix: list[list[Cell]] = []
        self.rows = rows
        self.cols = cols
        self.data = data

    def add_cell(self, cell: Cell, x: int) -> None:
        """Append a cell to a specific row.

        Args:
            cell: The Cell object to add.
            x: The row index to append the cell to.
        """
        self._matrix[x].append(cell)

    def create_cell(self, x: int, y: int) -> Cell:
        """Factory method to create a new Cell at given position.

        Args:
            x: The row index for the new cell.
            y: The column index for the new cell.

        Returns:
            A new Cell object at position (x, y).
        """
        return Cell(x, y)

    def reset_matrix(self) -> None:
        """Clear the matrix by removing all cells."""
        self._matrix = []

    def generate_rows(self, rows: int) -> None:
        """Initialize empty rows in the matrix.

        Args:
            rows: Number of empty rows to create.
        """
        for _ in range(rows):
            row: list[Cell] = []
            self._matrix.append(row)

    def generate_grid(self) -> list[list[Any]]:
        """Build the full grid with all cells having closed walls.

        Creates the complete maze grid, applies any patterns, and
        validates entry/exit positions.

        Returns:
            2D list of Cell objects representing the maze grid.
        """
        self.generate_rows(self.rows)
        for i in range(self.rows):
            for j in range(self.cols):
                cell = self.create_cell(i, j)
                self.add_cell(cell, i)
        self.add_pattern()
        self.check_entry_exit()
        return self._matrix

    def fix_walls(self, x: int, y: int) -> None:
        """Mark a cell as part of the pattern.

        Sets the cell's in_pattern, visited, and paint flags to True.

        Args:
            x: Row index of the cell.
            y: Column index of the cell.
        """
        self._matrix[x][y].in_pattern = True
        self._matrix[x][y].visited = True
        self._matrix[x][y].paint = True

    def check_entry_exit(self) -> None:
        """Validate that entry and exit are not inside the pattern.

        Raises:
            SystemExit: If entry or exit overlaps with the pattern.
        """
        for y, row in enumerate(self._matrix):
            for x, col in enumerate(row):
                if col.in_pattern and ((y, x) == self.data.ENTRY
                                       or (y, x) == self.data.EXIT):
                    sys.exit("Entry/Exit cannot be inside the pattern.")

    def add_pattern(self) -> None:
        """Add a predefined pattern to the center of the maze.

        Creates a decorative pattern by marking specific cells
        as obstacles in the middle of the maze grid.
        """
        row = (self.rows // 2)
        col = (self.cols // 2)
        i = 0
        while i < self.rows:
            j = 0
            while j < self.cols:
                if i == row and (col < j <= col + 3 or col - 3 <= j < col):
                    self.fix_walls(i, j)
                if i == row - 2 and (j == col - 3 or col < j <= col + 3):
                    self.fix_walls(i, j)
                if i == row - 1 and (j == col - 3 or j == col + 3):
                    self.fix_walls(i, j)
                if i == row + 1 and (j == col + 1 or j == col - 1):
                    self.fix_walls(i, j)
                if i == row + 2 and (j == col - 1 or col < j <= col + 3):
                    self.fix_walls(i, j)
                j += 1
            i += 1

from A_Maze_Ing.core.Cell import Cell
from typing import Any
from A_Maze_Ing.input_output.configParse import CheckConfig
import sys


class Matrix:
    """Manages the 2D grid of Cell objects for the maze."""

    def __init__(self, cols: int, rows: int, data: CheckConfig) -> None:
        self._matrix: list[list[Cell]] = []
        self.rows = rows
        self.cols = cols
        self.data = data

    def add_cell(self, cell: Cell, x: int) -> None:
        """Append a cell to row x."""
        self._matrix[x].append(cell)

    def create_cell(self, x: int, y: int) -> Cell:
        """Factory method to create a new Cell at position (x, y)."""
        return Cell(x, y)

    def reset_matrix(self) -> None:
        self._matrix = []

    def generate_rows(self, rows: int) -> None:
        """Initialize empty rows in the matrix."""
        for _ in range(rows):
            row: list[Cell] = []
            self._matrix.append(row)

    def generate_grid(self) -> list[list[Any]]:
        """Build the full grid with all cells having closed walls (1111)."""
        self.generate_rows(self.rows)
        for i in range(self.rows):
            for j in range(self.cols):
                cell = self.create_cell(i, j)
                self.add_cell(cell, i)
        self.add_pattern()
        self.check_entry_exit()
        return self._matrix

    def fix_walls(self, x: int, y: int) -> None:
        self._matrix[x][y].in_pattern = True
        self._matrix[x][y].visited = True
        self._matrix[x][y].paint = True

    def check_entry_exit(self) -> None:
        for y, row in enumerate(self._matrix):
            for x, col in enumerate(row):
                if col.in_pattern and ((y, x) == self.data.ENTRY
                                       or (y, x) == self.data.EXIT):
                    sys.exit("Entry/Exit cannot be inside the pattern.")

    def add_pattern(self) -> None:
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

"""Output file module for maze serialization.

This module handles converting the maze grid to hexadecimal format
and writing it to a file along with entry/exit information.
"""

import os
from typing import Any


class maze_info:
    """Handles maze output and file serialization.

    Converts the maze grid to hexadecimal representation and
    writes the complete maze data to a file.

    Attributes:
        grid: 2D list of Cell objects representing the maze.
        file_name: Output file path for the maze data.
    """

    def __init__(self, grid: list[list[Any]], file_name: str) -> None:
        """Initialize the maze info handler.

        Args:
            grid: 2D list of Cell objects representing the maze.
            file_name: Path to the output file.
        """
        self.grid = grid
        self.file_name = file_name

    def convert(self, num: int) -> str:
        """Convert an integer to hexadecimal string.

        Args:
            num: Integer value to convert (0-15 for single hex digit).

        Returns:
            Hexadecimal string representation of the number.
        """
        hex = ""
        if num == 0:
            hex += "0"
            return hex
        base = "0123456789ABCDEF"
        while num > 15:
            hex += base[num % 16]
            num //= 16
        hex += base[num % 16]
        hex = hex[::-1]
        return hex

    def print_to_file(self, hex: str, entry: tuple[int, int],
                      exit: tuple[int, int],
                      path: str) -> None:
        """Write maze data to the output file.

        Writes the hexadecimal maze representation, entry/exit coordinates,
        and solution path to the specified file.

        Args:
            hex: Hexadecimal string representation of the maze.
            entry: Entry point coordinates as (row, column) tuple.
            exit: Exit point coordinates as (row, column) tuple.
            path: Solution path string (directional characters).
        """
        if os.path.exists(self.file_name):
            with open(self.file_name, "w"):
                pass

        x, y = entry
        i, j = exit

        with open(self.file_name, "a") as file:
            file.write(hex)
            file.write("\n")
            file.write(str(x) + "," + str(y))
            file.write("\n")
            file.write(str(i) + "," + str(j))
            file.write("\n")
            if path:
                file.write(path)

    def to_hex(self) -> str:
        """Convert the entire maze grid to hexadecimal format.

        Returns:
            Multi-line string with each cell's wall configuration
            as a hexadecimal character.
        """
        hex = ""
        for row in self.grid:
            line = ""
            for col in row:
                line += self.convert(col.get_walls())
            line += "\n"
            hex += line
        return hex

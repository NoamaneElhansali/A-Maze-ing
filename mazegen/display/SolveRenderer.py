from mazegen.input_output import maze_info
from typing import Any
from mazegen.maze import Maze


class SolveRenderer:
    """
    Handles maze solving and outputting the solution to a file.

    This class interacts with a Maze instance to run the solving algorithm
    and saves the solution path to an output file in a specific format.

    Attributes:
        screen (Any): The Display object containing the maze grid and
          configuration.
    """
    def __init__(self, screen: Any) -> None:
        """
        Initialize the SolveRenderer with a display/screen object.

        Args:
            screen (Any): Display object managing maze windows, grid, and
              configuration.
        """
        self.screen = screen

    def run_solve_algo(self, maze: Maze) -> None:
        """
        Solve the given maze and output the solution to a file.

        This method performs the following actions:
        1. Solves the maze and retrieves the solution path.
        2. Converts the maze information into a hex format using `maze_info`.
        3. Prints the hex-formatted maze, entry, exit, and solution path to
          the output file.

        Args:
            maze (Maze): The Maze instance to solve.
        """
        path = maze.solve_maze()
        hex = maze_info(self.screen.grid, self.screen.data.OUTPUT_FILE)
        h = hex.to_hex()
        hex.print_to_file(h, self.screen.data.ENTRY, self.screen.data.EXIT,
                          path)

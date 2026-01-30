from A_Maze_Ing.input_output.output_file import maze_info
from typing import Any
from A_Maze_Ing.maze.maze import Maze


class SolveRenderer:
    def __init__(self, screen: Any) -> None:
        self.screen = screen

    def run_solve_algo(self, maze: Maze) -> None:
        path = maze.solve_maze()
        hex = maze_info(self.screen.grid, self.screen.data.OUTPUT_FILE)
        h = hex.to_hex()
        hex.print_to_file(h, self.screen.data.ENTRY, self.screen.data.EXIT,
                          path)

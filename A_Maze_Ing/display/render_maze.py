from .InputController import InputController
from .MazeRenderer import MazeRenderer
from .SolveRenderer import SolveRenderer
from .StatusPanel import StatusPanel
from .GenerationMaze import GenerationMaze
import sys
from A_Maze_Ing.input_output.configParse import CheckConfig
from typing import Any
from A_Maze_Ing.core.matrix import Matrix
import os


class Display:
    def __init__(self, matrix: Matrix, data: CheckConfig, stdscr: Any) -> None:
        self.matrix = matrix
        self.grid: list[list[Any]] = []
        self.stdscr = stdscr
        self.maze_win: Any = None
        self.outout_maze_win: Any = None
        self.status_win: Any = None
        self.control_win: Any = None
        self.data = data
        self.inputController = InputController(self)
        self.mazeRenderer = MazeRenderer(self)
        self.solveRenderer = SolveRenderer(self)
        self.statusPanel = StatusPanel(self)
        self.generationMaze = GenerationMaze(self)

    def create_win(self, height: int, width: int, x: int, y: int) -> Any:
        return self.stdscr.subwin(height, width, x, y)

    def generate_new_grid(self) -> None:
        self.matrix.reset_matrix()
        self.grid = self.matrix.generate_grid()

    def create_screen(self) -> None:
        try:
            h, w = self.stdscr.getmaxyx()

            w_screen_maze = int(w * 0.8)
            h_screen_maze = int(h * 0.8)
            self.maze_win = self.create_win(h_screen_maze, w_screen_maze, 0, 0)

            w_screen_out_maze = w - w_screen_maze
            self.outout_maze_win = self.create_win(
                h,
                w_screen_out_maze, 0, w_screen_maze)

            w_screen_control = int(w_screen_maze * 0.7)
            h_screen_control = h - h_screen_maze
            self.control_win = self.create_win(
                h_screen_control, w_screen_control,
                h_screen_maze, 0)

            w_screen_status = w_screen_maze - w_screen_control
            self.status_win = self.create_win(
                h_screen_control, w_screen_status, h_screen_maze,
                w_screen_control)
        except Exception as e:
            sys.exit(f"Error: {e}")

    def show_output(self, file: str) -> None:
        self.outout_maze_win.clear()
        self.outout_maze_win.box()
        _, w = self.outout_maze_win.getmaxyx()
        self.outout_maze_win.addstr(0, w // 3, " OUTPUT-MAZE ")
        if os.path.exists(self.file_name):
            with open(self.file_name, "w"):
                pass
        with open(file, "r") as f:
            i = 2
            step = w - 6
            for x in f.readlines():
                line = x[0:len(x) - 1]
                for j in range(0, len(line), step):
                    self.outout_maze_win.addstr(i, 3, f"{line[j:j + step]}")
                    i += 1

    def screen_output_maze(self) -> None:
        self.outout_maze_win.box()
        self.show_output(self.data.OUTPUT_FILE)

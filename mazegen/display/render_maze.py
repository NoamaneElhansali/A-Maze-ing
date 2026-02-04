from .InputController import InputController
from .MazeRenderer import MazeRenderer
from .SolveRenderer import SolveRenderer
from .StatusPanel import StatusPanel
from .GenerationMaze import GenerationMaze
import sys
from mazegen.input_output import CheckConfig
from typing import Any
from mazegen.core import Matrix
import os


class Display:
    """
    Handles all aspects of displaying and managing the maze interface.

    This class coordinates the creation of different windows in the terminal,
    handles input via InputController, renders the maze and solution, and
    manages status and control panels.

    Attributes:
        matrix (Matrix): Maze matrix handler for generating and resetting the
          maze grid.
        grid (list[list[Any]]): Current representation of the maze grid.
        stdscr (Any): Main curses screen object.
        maze_win (Any): Window for displaying the maze.
        outout_maze_win (Any): Window for displaying maze output.
        status_win (Any): Window for status panel.
        control_win (Any): Window for control panel.
        data (CheckConfig): Configuration data.
        inputController (InputController): Handles user input.
        mazeRenderer (MazeRenderer): Handles maze rendering.
        solveRenderer (SolveRenderer): Handles solution rendering.
        statusPanel (StatusPanel): Handles status updates.
        generationMaze (GenerationMaze): Handles maze generation process.
    """
    def __init__(self, matrix: Matrix, data: CheckConfig, stdscr: Any) -> None:
        """
        Initialize the Display object with maze matrix, configuration, and
          screen.

        Args:
            matrix (Matrix): Maze matrix object to generate and manage the
              maze.
            data (CheckConfig): Configuration object with display and file
              settings.
            stdscr (Any): Main curses screen object.
        """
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
        """
        Create a new subwindow at a specified position and size.

        Args:
            height (int): Height of the window.
            width (int): Width of the window.
            x (int): Starting row position of the window.
            y (int): Starting column position of the window.

        Returns:
            Any: Newly created window object.
        """
        return self.stdscr.subwin(height, width, x, y)

    def generate_new_grid(self) -> None:
        """
        Reset the maze matrix and generate a new grid.
        """
        self.matrix.reset_matrix()
        self.grid = self.matrix.generate_grid()

    def create_screen(self) -> None:
        """
        Create and position all windows in the display.

        Initializes windows for maze display, output display, control panel,
        and status panel based on the terminal size. Exits if window creation
          fails.
        """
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
        """
        Display the contents of a maze output file in the output window.

        Args:
            file (str): Path to the output file.
        """
        self.outout_maze_win.clear()
        self.outout_maze_win.box()
        _, w = self.outout_maze_win.getmaxyx()
        self.outout_maze_win.addstr(0, w // 3, " OUTPUT-MAZE ")
        if not os.path.exists(file):
            with open(file, "w"):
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
        """
        Draw the output maze window and populate it with the output file.
        """
        self.outout_maze_win.box()
        self.show_output(self.data.OUTPUT_FILE)

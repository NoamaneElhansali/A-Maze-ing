from .InputController import InputController
from .MazeRenderer import MazeRenderer
from .SolveRenderer import SolveRenderer
from .StatusPanel import StatusPanel
from .GenerationMaze import GenerationMaze
import sys


class Display:
    def __init__(self, matrix, data, stdscr):
        self.matrix = matrix
        self.grid = []
        self.stdscr = stdscr
        self.maze_win = None
        self.outout_maze_win = None
        self.status_win = None
        self.control_win = None
        self.data = data
        self.inputController = InputController(self)
        self.mazeRenderer = MazeRenderer(self)
        self.solveRenderer = SolveRenderer(self)
        self.statusPanel = StatusPanel(self)
        self.generationMaze = GenerationMaze(self)

    def create_win(self, height: int, width: int, x: int, y: int):
        return self.stdscr.subwin(height, width, x, y)

    def generate_new_grid(self):
        self.matrix.reset_matrix()
        self.grid = self.matrix.generate_grid()

    def create_screen(self):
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
            sys.exit(f"Error Size: {e}")

    def show_output(self, file):
        self.outout_maze_win.clear()
        self.outout_maze_win.box()
        _, w = self.outout_maze_win.getmaxyx()
        self.outout_maze_win.addstr(0, w // 3, " OUTPUT-MAZE ")
        with open(file, "r") as f:
            i = 2
            step = w - 6
            for x in f.readlines():
                line = x[0:len(x) - 1]
                for j in range(0, len(line), step):
                    self.outout_maze_win.addstr(i, 3, f"{line[j:j + step]}")
                    i += 1

    def screen_output_maze(self):
        self.outout_maze_win.box()
        self.show_output(self.data.OUTPUT_FILE)

from mazegen.maze import Maze
from mazegen.maze import Flags
from typing import Any


class GenerationMaze:
    """
    Handles maze generation and screen updates based on user actions.

    This class interacts with the Display object to generate a new maze,
    draw it on the screen, solve it, or show specific patterns.

    Attributes:
        screen (Any): The Display object containing maze windows, renderers,
          and status panel.
    """
    def __init__(self, screen: Any) -> None:
        """
        Initialize the GenerationMaze controller with a display/screen object.

        Args:
            screen (Any): Display object managing maze windows, renderers,
              and configuration.
        """
        self.screen = screen

    def create_new_maze(self, algo: str) -> None:
        """
        Generate a new maze using the specified algorithm and update the
          screen.

        Args:
            algo (str): The maze generation algorithm to use (e.g., 'DFS' or
              'PRIM').

        Actions:
            - Resets the grid.
            - Creates a Maze instance.
            - Runs the maze generation algorithm.
            - Solves the maze using the SolveRenderer.
        """
        self.screen.generate_new_grid()
        maze = Maze(self.screen.grid, self.screen.data,
                    self.screen.mazeRenderer.draw_grid,
                    self.screen.mazeRenderer.draw_solve)
        maze.create_maze(algo)
        self.screen.solveRenderer.run_solve_algo(maze)

    def screen_maze(self, flags: Flags) -> None:
        """
        Update the maze screen based on a specific action flag.

        Args:
            flags (Flags): Action flag indicating what to display:
                - DRAW_SOLVE: Draw the solved path.
                - SHOW_PATTERN: Display a predefined pattern.
                - GENERATE_MAZE: Generate a new maze and draw it.
                - RESET_MAZE: Reset the maze grid and clear any solved path.
        """
        if flags == Flags.DRAW_SOLVE:
            self.screen.mazeRenderer.draw_solve(self.screen.mazeRenderer.path,
                                                1)
            return
        self.screen.maze_win.clear()
        self.screen.maze_win.box()

        if flags == Flags.SHOW_PATTERN:
            self.screen.maze_win.clear()
            self.screen.mazeRenderer.show_pattern()

        if flags == Flags.GENERATE_MAZE:
            self.create_new_maze(self.screen.statusPanel.status['Algo'])
            self.screen.mazeRenderer.draw_grid(self.screen.grid)
            self.screen.show_output(self.screen.data.OUTPUT_FILE)
            self.screen.outout_maze_win.refresh()

        if flags == Flags.RESET_MAZE:
            self.screen.generate_new_grid()
            self.screen.mazeRenderer.draw_grid(self.screen.grid)
            self.screen.mazeRenderer.path = []
        self.screen.maze_win.refresh()

from maze.maze import Maze
from maze.Flags import Flags


class GenerationMaze:
    def __init__(self, screen):
        self.screen = screen

    def create_new_maze(self, algo):
        self.screen.generate_new_grid()
        maze = Maze(self.screen.grid, self.screen.data,
                    self.screen.mazeRenderer.draw_grid,
                    self.screen.mazeRenderer.draw_solve)
        maze.create_maze(algo)
        self.screen.solveRenderer.run_solve_algo(maze)

    def screen_maze(self, flags):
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
        self.screen.maze_win.refresh()

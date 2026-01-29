from maze.maze import Maze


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
        if flags == 3:
            self.screen.mazeRenderer.draw_solve(self.screen.mazeRenderer.path,
                                                1)
            return
        self.screen.maze_win.clear()
        self.screen.maze_win.box()
        if flags == 0:
            self.screen.maze_win.clear()
            self.screen.mazeRenderer.show_pattern()
        # if flags == 1:
        #     self.show_message_help()
        if flags == 2:
            self.create_new_maze(self.screen.statusPanel.status['Algo'])
            self.screen.mazeRenderer.draw_grid(self.screen.grid)
            self.screen.show_output(self.screen.data.OUTPUT_FILE)
            self.screen.outout_maze_win.refresh()
        if flags == 4:
            self.screen.generate_new_grid()
            self.screen.mazeRenderer.draw_grid(self.screen.grid)
        self.screen.maze_win.refresh()

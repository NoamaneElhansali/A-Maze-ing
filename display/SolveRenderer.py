from input_output.output_file import maze_info


class SolveRenderer:
    def __init__(self, screen):
        self.screen = screen

    def run_solve_algo(self, maze):
        path = maze.solve_maze()
        hex = maze_info(self.screen.grid, self.screen.data.OUTPUT_FILE)
        h = hex.to_hex()
        hex.print_to_file(h, self.screen.data.ENTRY, self.screen.data.EXIT,
                          path)

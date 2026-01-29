from algorithms.dfs import Dfs
from algorithms.bfs import Bfs
import random
from algorithms.PrimAlgo import PrimAlgo


class Maze:
    def __init__(self, matrix, data, draw_grid, draw_solve):
        self.matrix = matrix
        self.rows = data.HEIGHT
        self.cols = data.WIDTH
        self.entry = data.ENTRY
        self.exit = data.EXIT
        self.seed = random.Random(data.SEED)
        self.perfect = data.PERFECT
        self.draw_grid = draw_grid
        self.draw_solve = draw_solve

    def create_maze(self, algo):
        if algo == "DFS":
            maze = Dfs(self)
            maze.generate_dfs()
        elif algo == "PRIM":
            maze = PrimAlgo(self)
            maze.generate_maze()

    def solve_maze(self):
        path = Bfs(self)
        return path.solve()


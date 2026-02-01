from A_Maze_Ing.algorithms.dfs import Dfs
from A_Maze_Ing.algorithms.bfs import Bfs
import random
from A_Maze_Ing.algorithms.PrimAlgo import PrimAlgo
from A_Maze_Ing.input_output.configParse import CheckConfig
from typing import Callable
from typing import Any


class Maze:
    def __init__(self, matrix: Any, data: CheckConfig,
                 draw_grid: Callable[[Any], None],
                 draw_solve: Callable[[Any, int], None]) -> None:
        self.matrix = matrix
        self.rows = data.HEIGHT
        self.cols = data.WIDTH
        self.entry = data.ENTRY
        self.exit = data.EXIT
        self.seed = random.Random(data.SEED)
        self.perfect = data.PERFECT
        self.draw_grid = draw_grid
        self.draw_solve = draw_solve

    def create_maze(self, algo: str) -> None:
        if algo == "DFS":
            maze_dfs: Dfs = Dfs(self)
            maze_dfs.generate_dfs()
        elif algo == "PRIM":
            maze_prim: PrimAlgo = PrimAlgo(self)
            maze_prim.generate_maze()

    def solve_maze(self) -> str:
        path = Bfs(self)
        return str(path.solve())

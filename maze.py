from DFS import Dfs
import random
import configParse as ConfigParse
from  ErrorHandler import ParseError


class Maze:
    def __init__(self, matrix, data):
        self.matrix = matrix
        self.rows = data["WIDTH"]
        self.cols = data["HEIGHT"]
        self.seed = random.Random(data["SEED"])
        self.perfect = data["PERFECT"]

    def create_maze(self, algo):
        if algo == "DFS":
            maze = Dfs(self)
            maze.generate_dfs()

from dfs import Dfs
from bfs import Bfs
import random
import configParse as ConfigParse
from  ErrorHandler import ParseError


class Maze:
    def __init__(self, matrix, data):
        self.matrix = matrix
        self.rows = data["WIDTH"]
        self.cols = data["HEIGHT"]
        self.entry = data["ENTRY"]
        self.exit = data["EXIT"]
        self.seed = random.Random(data["SEED"])
        self.perfect = data["PERFECT"]

    def create_maze(self, algo):
        if algo == "DFS":
            maze = Dfs(self)
            maze.generate_dfs()
    
    def solve_maze(self):
        path = Bfs(self)
        return path.solve() 

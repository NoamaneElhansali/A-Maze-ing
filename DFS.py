import random
from typing import List, Tuple
from enums import Wall


class Dfs:
    def __init__(self, maze):
        self.maze = maze
        self.cell = self.maze.matrix

    def generate(self, x = 0, y = 0):
        if x < 0 or x >= self.maze.rows or y < 0 or y >= self.maze.cols:
            return
        
        if self.cell[x][y].visited:
            return
        
        self.cell[x][y].seen(True)
        
        neighbors = {
            "top": 0,
            "right": 0,
            "bottom": 0,
            "left": 0
        }

        def choose_dir(neighbor):
            if x - 1 >= 0 and not self.cell[x - 1][y].visited:
                neighbor["top"] = 1
            if y + 1 < self.maze.cols and not self.cell[x][y + 1].visited:
                neighbor["right"] = 1
            if x + 1 < self.maze.rows and not self.cell[x + 1][y].visited:
                neighbor["bottom"] = 1
            if y - 1 >= 0 and not self.cell[x][y - 1].visited:
                neighbor["left"] = 1

        if self.maze.perefect:
            self.choose_dir(neighbors)
        else :
            if self.maze.seed.random() < 0.2:
                if x - 1 >= 0:
                    neighbors["top"] = 1
                if y + 1 < self.maze.cols:
                    neighbors["right"] = 1
                if x + 1 < self.maze.rows:
                    neighbors["bottom"] = 1
                if y - 1 >= 0:
                    neighbors["left"] = 1
            else:
                self.choose_dir(neighbors)

        dirs = [k for k,v in neighbors if v == 1]
        diractions = self.maze.seed.shuffle(dirs)

        for diranction in diractions:
            self.update_walls(diranction)
            
        def update_walls(self, diranction):
            if diranction == "right":
                self.cell[x][y].remove_wall(Wall.RIGHT)
                self.cell[x][y + 1].remove_wall(Wall.LEFT)
                self.generate(x, y + 1)
            elif diranction == "top":
                self.cell[x][y].remove_wall(Wall.TOP)
                self.cell[x - 1][y].remove_wall(Wall.BOTTOM)
                self.generate(x -1, y)
            elif diranction == "bottom":
                self.cell[x][y].remove_wall(Wall.BOTTOM)
                self.cell[x + 1][y + 1].remove_wall(Wall.TOP)
                self.generate(x + 1, y)
            elif diranction == "left":
                self.cell[x][y].remove_wall(Wall.LEFT)
                self.cell[x][y - 1].remove_wall(Wall.RIGHT)
                self.generate(x, y - 1)

    def solve(self):
        start = (0, 0)
        end = (10, 10)
        queue = []
        queue.append(start)
        visited = set()
        visited.add(end)
        parent = {}
        
        while queue:
            cur = queue.pop(0)
            if cur == end:
                break
            for wall in self.next_dirctions(cur, parent, visited):
                queue.append(wall)

    def next_dirctions(self, cur, parent, visited):
        diractions = []
        x, y = cur
        if x - 1 >= 0:
            if self.cell[x - 1][y].has_wall(Wall.TOP) and not self.cell[x - 1][y].location not in visited:
                visited.add(self.cell[x - 1][y].location)
                diractions.append(self.cell[x - 1][y].location)
                parent[self.cell[x - 1][y].location] = cur

        if x + 1 < self.maze.rows:
            if self.cell[x + 1][y].has_wall(Wall.BOTTOM) and not self.cell[x + 1][y].location not in visited:
                visited.add(self.cell[x + 1][y].location)
                diractions.append(self.cell[x + 1][y].location)
                parent[self.cell[x + 1][y].location] = cur

        if y - 1 >= 0:
            if self.cell[x][y - 1].has_wall(Wall.TOP) and not self.cell[x][y - 1].location not in visited:
                visited.add(self.cell[x][y - 1].location)
                diractions.append(self.cell[x][y - 1].location)
                parent[self.cell[x][y - 1].location] = cur

        if y + 1 < self.maze.cols:
            if self.cell[x][y + 1].has_wall(Wall.TOP) and not self.cell[x][y + 1].location not in visited:
                visited.add(self.cell[x][y + 1].location)
                diractions.append(self.cell[x][y + 1].location)
                parent[self.cell[x][y + 1].location] = cur
        
        return diractions


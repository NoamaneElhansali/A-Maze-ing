import random
from typing import List, Tuple
from enums import Wall


class Dfs:
    """Depth-First Search maze generator and solver."""
    
    def __init__(self, maze):
        self.maze = maze
        self.cell = self.maze.matrix  # 2D grid of cells

    def choose_dir(self, neighbor, x, y):
        """Mark unvisited neighbors as available directions."""
        if x - 1 >= 0 and not self.cell[x - 1][y].visited:
            neighbor["top"] = 1
        if y + 1 < self.maze.cols and not self.cell[x][y + 1].visited:
            neighbor["right"] = 1
        if x + 1 < self.maze.rows and not self.cell[x + 1][y].visited:
            neighbor["bottom"] = 1
        if y - 1 >= 0 and not self.cell[x][y - 1].visited:
            neighbor["left"] = 1
    
    def update_walls(self, diranction, x, y):
        """Remove walls between current cell and neighbor, then recurse."""

        if diranction == "right" and not self.cell[x][y + 1].visited:
            self.cell[x][y].remove_wall(Wall.RIGHT)
            self.cell[x][y + 1].remove_wall(Wall.LEFT)
            self.generate(x, y + 1)
        elif diranction == "top" and not self.cell[x - 1][y].visited:
            self.cell[x][y].remove_wall(Wall.TOP)
            self.cell[x - 1][y].remove_wall(Wall.BOTTOM)
            self.generate(x -1, y)
        elif diranction == "bottom" and not self.cell[x + 1][y].visited:
            self.cell[x][y].remove_wall(Wall.BOTTOM)
            self.cell[x + 1][y].remove_wall(Wall.TOP)
            self.generate(x + 1, y)
        elif diranction == "left" and not self.cell[x][y - 1].visited:
            self.cell[x][y].remove_wall(Wall.LEFT)
            self.cell[x][y - 1].remove_wall(Wall.RIGHT)
            self.generate(x, y - 1)

    def fix_walls(self, x, y):
        """Set cell walls to closed (15 = all walls) and update neighbors."""
        self.cell[x][y].walls = 15
        self.cell[x][y].visited = True
        self.cell[x][y].paint = True
        self.cell[x + 1][y].add_wall(Wall.TOP)
        self.cell[x][y + 1].add_wall(Wall.LEFT)
        self.cell[x][y - 1].add_wall(Wall.RIGHT)
        self.cell[x - 1][y].add_wall(Wall.BOTTOM)

    def write_number(self):
        """Draw a pattern in the center of the maze (decorative feature)."""
        row = (self.maze.rows // 2)
        col = (self.maze.cols // 2)
        i = 0
        while i < self.maze.rows:
            j = 0
            while j < self.maze.cols:
                if i == row and (col < j <= col + 3 or col - 3 <= j < col):
                    self.cell[i][j].walls = 15
                    self.fix_walls(i, j)
                if i == row - 2 and (j == col - 3 or  col < j <= col + 3):
                    self.cell[i][j].walls = 15
                    self.fix_walls(i, j)
                if i == row - 1 and (j == col - 3 or j == col + 3):
                    self.cell[i][j].walls = 15
                    self.fix_walls(i, j)
                if i == row + 1 and (j == col + 1 or j == col - 1):
                    self.cell[i][j].walls = 15
                    self.fix_walls(i, j)
                    self.cell[i][j].visited = True
                if i == row + 2 and (j == col - 1 or col < j <= col + 3):
                    self.cell[i][j].walls = 15
                    self.fix_walls(i, j)
                j += 1
            i += 1

    def generate(self, x = 0, y = 0):
        """Recursively generate maze using DFS from position (x, y)."""
        # Bounds check
        if x < 0 or x >= self.maze.rows or y < 0 or y >= self.maze.cols:
            return

        # Skip already visited cells
        if self.cell[x][y].visited:
            return

        self.cell[x][y].seen(True)

        # Track available neighbor directions
        neighbors = {
            "top": 0,
            "right": 0,
            "bottom": 0,
            "left": 0
        }

        if self.maze.perfect:
            # Perfect maze: only visit unvisited neighbors
            self.choose_dir(neighbors, x, y)
        else:
            # Imperfect maze: 20% chance to allow any valid direction
            if self.maze.seed.random() < 0.1:
                if x - 1 >= 0:
                    neighbors["top"] = 1
                if y + 1 < self.maze.cols:
                    neighbors["right"] = 1
                if x + 1 < self.maze.rows:
                    neighbors["bottom"] = 1
                if y - 1 >= 0:
                    neighbors["left"] = 1
            else:
                self.choose_dir(neighbors, x , y)

        # Shuffle directions for randomized maze generation
        diractions = [k for k,v in neighbors.items() if v == 1]
        self.maze.seed.shuffle(diractions)

        # Explore each direction
        for diranction in diractions:
            if self.maze.perfect:
                self.update_walls(diranction, x, y)
            else:
                if self.maze.seed.random() < 0.05:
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
                        self.cell[x + 1][y].remove_wall(Wall.TOP)
                        self.generate(x + 1, y)
                    elif diranction == "left":
                        self.cell[x][y].remove_wall(Wall.LEFT)
                        self.cell[x][y - 1].remove_wall(Wall.RIGHT)
                        self.generate(x, y - 1)
                else:
                    self.update_walls(diranction, x, y)


    
    def generate_dfs(self):
        """Main entry point: generate the maze with DFS algorithm."""
        self.write_number()
        self.generate()
        self.write_number()


    # TODO: still working on it 
    def solve(self):
        """BFS-based maze solver (work in progress)."""
        start = (0, 0)
        end = (10, 10)
        queue = []
        queue.append(start)
        visited = set()
        visited.add(end)
        parent = {}  # Track path for reconstruction
        
        while queue:
            cur = queue.pop(0)
            if cur == end:
                break
            for wall in self.next_dirctions(cur, parent, visited):
                queue.append(wall)

    def next_dirctions(self, cur, parent, visited):
        """Get valid adjacent cells for pathfinding."""
        diractions = []
        x, y = cur
        if x - 1 >= 0:
            if self.cell[x - 1][y].has_wall(Wall.TOP) and self.cell[x - 1][y].location not in visited:
                visited.add(self.cell[x - 1][y].location)
                diractions.append(self.cell[x - 1][y].location)
                parent[self.cell[x - 1][y].location] = cur

        if x + 1 < self.maze.rows:
            if self.cell[x + 1][y].has_wall(Wall.BOTTOM) and self.cell[x + 1][y].location not in visited:
                visited.add(self.cell[x + 1][y].location)
                diractions.append(self.cell[x + 1][y].location)
                parent[self.cell[x + 1][y].location] = cur

        if y - 1 >= 0:
            if self.cell[x][y - 1].has_wall(Wall.TOP) and self.cell[x][y - 1].location not in visited:
                visited.add(self.cell[x][y - 1].location)
                diractions.append(self.cell[x][y - 1].location)
                parent[self.cell[x][y - 1].location] = cur

        if y + 1 < self.maze.cols:
            if self.cell[x][y + 1].has_wall(Wall.TOP) and self.cell[x][y + 1].location not in visited:
                visited.add(self.cell[x][y + 1].location)
                diractions.append(self.cell[x][y + 1].location)
                parent[self.cell[x][y + 1].location] = cur
        
        return diractions


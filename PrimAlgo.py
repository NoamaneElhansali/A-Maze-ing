# from maze import Maze
from enums import Wall
import time


class PrimAlgo:
    def __init__(self, maze_p):
        self.width = maze_p.rows
        self.height = maze_p.cols
        self.frontier = []
        self.seed = maze_p.seed
        self.grid = maze_p.matrix
        self.start = self.get_start()
        self.perfect = maze_p.perfect
        self.draw_grid = maze_p.draw_grid

    def neighbors(self, x: int, y: int) -> list:
        n = []

        if x > 0:
            n.append((x - 1, y, 0, 0))
        if x < self.width - 1:
            n.append((x + 1, y, 0, 0))
        if y > 0:
            n.append((x, y - 1, 0, 0))
        if y < self.height - 1:
            n.append((x, y + 1, 0, 0))
        return n

    def get_start(self):
        start_x = self.seed.randint(0, self.width - 1)
        start_y = self.seed.randint(0, self.height - 1)
        return (start_x, start_y)

    def visited(self, cell):
        i, j = cell
        self.grid[i][j].visited = True

    def gen_frontier(self):
        start_x, start_y = self.start
        self.visited(self.start)

        for nx, ny, _, _ in self.neighbors(start_x, start_y):
            if not self.is_visited(nx, ny) and not self.is_in_pattern(nx, ny):
                self.frontier.append((nx, ny, start_x, start_y))

    def is_visited(self, x, y):
        return self.grid[x][y].visited

    def is_in_pattern(self, x, y):
        return self.grid[x][y].in_pattern

    def remove_wall_between(self, current_x, current_y,
                            parent_x, parent_y):
        dx = current_x - parent_x
        dy = current_y - parent_y

        if dx == 1:
            self.grid[current_x][current_y].remove_wall(Wall.TOP)
            self.grid[parent_x][parent_y].remove_wall(Wall.BOTTOM)
        elif dx == -1:
            self.grid[current_x][current_y].remove_wall(Wall.BOTTOM)
            self.grid[parent_x][parent_y].remove_wall(Wall.TOP)
        elif dy == 1:
            self.grid[current_x][current_y].remove_wall(Wall.LEFT)
            self.grid[parent_x][parent_y].remove_wall(Wall.RIGHT)
        elif dy == -1:
            self.grid[current_x][current_y].remove_wall(Wall.RIGHT)
            self.grid[parent_x][parent_y].remove_wall(Wall.LEFT)
        self.draw_grid(self.grid)
        time.sleep(0.01)

    def prim_algo(self):
        self.gen_frontier()
        while self.frontier:
            f_idx = self.seed.randint(0, len(self.frontier) - 1)
            x, y, px, py = self.frontier.pop(f_idx)

            if self.is_visited(x, y):
                continue

            self.remove_wall_between(x, y, px, py)

            self.visited((x, y))

            for nx, ny, _, _ in self.neighbors(x, y):
                if not self.is_visited(nx, ny) \
                 and not self.is_in_pattern(nx, ny):
                    self.frontier.append((nx, ny, x, y))

    def generate_maze(self):
        self.prim_algo()
        if not self.perfect:
            self.loop_for_not_perfect(0.2)

    def loop_for_not_perfect(self, probability: float = 0.1):
        for x in range(0, self.width - 1):
            for y in range(0, self.height - 1):
                if self.seed.random() < probability:
                    neighbors = self.neighbors(x, y)
                    nx, ny, _, _ = self.seed.choice(neighbors)
                    if self.is_visited(x, y) and self.is_visited(nx, ny) \
                            and not self.is_in_pattern(x, y) and not \
                            self.is_in_pattern(nx, ny):
                        self.remove_wall_between(x, y, nx, ny)

    def lock_cell(self, x, y):
        cell = self.grid[x][y]
        cell._walls = 15
        cell.paint = True
        cell.visited = True

        if x + 1 < self.width:
            self.grid[x + 1][y].add_wall(Wall.TOP)
        if x - 1 >= 0:
            self.grid[x - 1][y].add_wall(Wall.BOTTOM)
        if y + 1 < self.height:
            self.grid[x][y + 1].add_wall(Wall.LEFT)
        if y - 1 >= 0:
            self.grid[x][y - 1].add_wall(Wall.RIGHT)

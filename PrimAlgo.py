from matrix import Matrix
import random
from enums import Wall


class PrimAlgo:
    def __init__(self, width: int = 4, height: int = 4):
        self.width = width
        self.height = height
        self.frontier = []
        self.grid = self.get_grid()
        self.start = self.get_start()

    def neighbors(self, x: int, y: int) -> list:
        n = []
        if x > 0:
            n.append((x - 1, y, Wall.LEFT, Wall.RIGHT))
        if x < self.width - 1:
            n.append((x + 1, y, Wall.RIGHT, Wall.LEFT))
        if y > 0:
            n.append((x, y - 1, Wall.TOP, Wall.BOTTOM))
        if y < self.height - 1:
            n.append((x, y + 1, Wall.BOTTOM, Wall.TOP))
        return n

    def get_start(self):
        start_x = random.randint(0, self.width - 1)
        start_y = random.randint(0, self.height - 1)
        return (start_x, start_y)

    def get_grid(self):
        matrix = Matrix(self.width, self.height)
        matrix.generate_grid()
        return matrix.get_matrix()

    def visite(self, potion):
        i, j = potion
        self.grid[i][j].seen(True)

    def gen_frontier(self):
        start_x, start_y = self.start
        self.visite(self.start)

        for nx, ny, _, _ in self.neighbors(start_x, start_y):
            self.frontier.append((nx, ny, start_x, start_y))

    def is_visited(self, x, y):
        return self.grid[x][y].visited

    def generate_maze(self):
        self.gen_frontier()
        while self.frontier:
            f_idx = random.randint(0, len(self.frontier) - 1)
            x, y, px, py = self.frontier.pop(f_idx)

            if self.is_visited(x, y):
                continue

            for nx, ny, cw, pw in self.neighbors(x, y):
                if nx == px and ny == py:
                    self.grid[x][y].remove_wall(cw)
                    self.grid[px][py].remove_wall(pw)
                    break
            self.visite((x, y))

            for nx, ny, _, _ in self.neighbors(x, y):
                if not self.is_visited(nx, ny):
                    self.frontier.append((nx, ny, x, y))

    def add_pattern(self):
        top_y = (prim.height - 5) // 2
        top_x = (prim.width - 7) // 2
        pattern_42 = [
            [1, 0, 1, 0, 1, 1, 1],
            [1, 0, 1, 0, 0, 0, 1],
            [1, 1, 1, 0, 1, 1, 1],
            [0, 0, 1, 0, 1, 0, 0],
            [0, 0, 1, 0, 1, 1, 1]
        ]

        for y, row in enumerate(pattern_42):
            for x, col in enumerate(row):
                if col == 1:
                    self.grid[top_x + x][top_y + y].paint = True


def print_maze(grid, width, height):
    RED = "\033[31m"
    RESET = "\033[0m"

    print("█" * (width * 2 + 1))

    for y in range(height):
        line = "█"
        for x in range(width):
            if grid[x][y].paint:
                line += f"{RED}█{RESET}"
            else:
                line += " "

            line += "█" if grid[x][y].has_wall(Wall.RIGHT) else " "
        print(line)

        line = "█"
        for x in range(width):
            if grid[x][y].paint:
                line += f"{RED}█{RESET}"
            else:
                line += "█" if grid[x][y].has_wall(Wall.BOTTOM) else " "
            line += "█"
        print(line)


prim = PrimAlgo(20, 20)
prim.generate_maze()
prim.add_pattern()
print_maze(prim.grid, 20, 20)

import time
from A_Maze_Ing.core.enums import Wall
from typing import Any


class Dfs:
    def __init__(self, maze: Any) -> None:
        self.maze = maze
        self.cell = self.maze.matrix

    def checker(self, x: int, y: int) -> bool:
        return x >= 0 <= y and x < self.maze.rows and y < self.maze.cols

    def valid_diraction(
            self, neighbors: dict[str, int], x: int, y: int,
            perfect: str) -> None:
        directions = {
            "top": (-1, 0),
            "right": (0, 1),
            "bottom": (1, 0),
            "left": (0, -1),
        }

        for direction, (i, j) in directions.items():
            dx = i + x
            dy = j + y
            condition = self.checker(dx, dy)

            if perfect:
                add_dir = condition and not self.cell[dx][dy].visited
            else:
                if self.maze.seed.random() < 0.07:
                    add_dir = condition and not self.cell[dx][dy].in_pattern
                else:
                    add_dir = condition and not self.cell[dx][dy].visited

            if add_dir:
                neighbors[direction] = 1

    def generate(self, x: int = 0, y: int = 0) -> None:
        if x < 0 or x >= self.maze.rows or y < 0 or y >= self.maze.cols:
            return

        if self.cell[x][y].visited:
            return

        self.cell[x][y].visited = True

        neighbors = {
            "top": 0,
            "right": 0,
            "bottom": 0,
            "left": 0
        }

        self.valid_diraction(neighbors, x, y, self.maze.perfect)

        directions = [
            direction for direction, value in neighbors.items() if value == 1
            ]
        self.maze.seed.shuffle(directions)

        for direction in directions:
            self.update_walls(direction, x, y, self.maze.perfect)

    def update_walls(
            self, direction: str, x: int, y: int, perfect: str) -> None:
        directions: dict[str, list[Any]] = {
            "top": [(-1, 0), Wall.TOP, Wall.BOTTOM],
            "right": [(0, 1), Wall.RIGHT, Wall.LEFT],
            "bottom": [(1, 0), Wall.BOTTOM, Wall.TOP],
            "left": [(0, -1), Wall.LEFT, Wall.RIGHT]
        }
        for way, (location, wall, opposite) in directions.items():
            dx = x + location[0]
            dy = y + location[1]

            if perfect:
                res = way == direction and not self.cell[dx][dy].visited
            else:
                if self.maze.seed.random() < 0.07:
                    res = way == direction and not self.cell[dx][dy].in_pattern
                else:
                    res = way == direction and not self.cell[dx][dy].visited

            if res:
                self.cell[x][y].remove_wall(wall)
                self.cell[dx][dy].remove_wall(opposite)
                self.maze.draw_grid(self.cell)
                time.sleep(0.01)
                self.generate(dx, dy)

    def generate_dfs(self) -> None:
        self.generate()

from core.enums import Wall
# from maze.maze import Maze


class Bfs:

    def __init__(self, maze):
        self.maze = maze
        self.cell = self.maze.matrix
        self.locations = []

    def set_directions(self, cur: tuple, visited: set, parent: dict) -> dict:
        data = {
            "top": [(-1, 0), Wall.BOTTOM],
            "right": [(0, 1), Wall.LEFT],
            "bottom": [(1, 0), Wall.TOP],
            "left": [(0, -1), Wall.RIGHT]
        }

        directions = []
        x, y = cur

        for (direction, wall) in data.values():
            dx = x + direction[0]
            dy = y + direction[1]

            if (0 <= dx < self.maze.rows and 0 <= dy < self.maze.cols):
                if (not self.cell[dx][dy].has_wall(wall) and
                        self.cell[dx][dy].location not in visited):
                    directions.append(self.cell[dx][dy].location)
                    parent[self.cell[dx][dy].location] = cur
                    visited.add(self.cell[dx][dy].location)

        return directions

    def solve(self):
        parent = {}
        queue = []
        visited = set()
        visited.add(self.maze.entry)
        queue.append(self.maze.entry)

        while queue:
            cur = queue.pop(0)
            if cur == self.maze.exit:
                break
            for neighbor in self.set_directions(cur, visited, parent):
                queue.append(neighbor)

        path = []
        path.append(cur)
        while True:
            path.insert(0, parent[cur])
            cur = parent[cur]
            if cur == self.maze.entry:
                break
        self.maze.draw_solve(path)
        path = self.make_path(path)
        return path

    def make_path(self, path: list[tuple]) -> str:

        way = ""
        x, y = path[0]
        for p in path:
            i, j = p
            if i > x:
                way += "S"
                x = i
            elif i < x:
                way += "N"
                x = i
            elif j > y:
                way += "W"
                y = j
            elif j < y:
                way += "E"
                y = j
        return way

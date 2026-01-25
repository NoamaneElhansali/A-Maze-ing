from enums import Wall
class Bfs:

    def __init__(self, maze):
        self.maze = maze
        self.cell = self.maze.matrix
    
    def set_directions(self, cur, visited, parent):
        directions = []
        x, y = cur
        if x - 1 >= 0:
            if not self.cell[x - 1][y].has_wall(Wall.BOTTOM) and self.cell[x - 1][y].location not in visited:
                directions.append(self.cell[x - 1][y].location)
                parent[self.cell[x - 1][y].location] = cur
                visited.add(self.cell[x - 1][y].location)

        if x + 1 < self.maze.rows:
            if not self.cell[x + 1][y].has_wall(Wall.TOP) and self.cell[x + 1][y].location not in visited:
                directions.append(self.cell[x + 1][y].location)
                parent[self.cell[x + 1][y].location] = cur
                visited.add(self.cell[x + 1][y].location)

        if y - 1 >= 0:
            if not self.cell[x][y - 1].has_wall(Wall.RIGHT) and self.cell[x][y - 1].location not in visited:
                directions.append(self.cell[x][y - 1].location)
                parent[self.cell[x][y - 1].location] = cur
                visited.add(self.cell[x][y - 1].location)

        if y + 1 < self.maze.cols:
            if not self.cell[x][y + 1].has_wall(Wall.LEFT) and self.cell[x][y + 1].location not in visited:
                directions.append(self.cell[x][y + 1].location)
                parent[self.cell[x][y + 1].location] = cur
                visited.add(self.cell[x][y + 1].location)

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
        try:
            while True:
                path.insert(0, parent[cur])
                cur = parent[cur]
                if cur == self.maze.entry:
                    break
        except Exception as e:
            print(f"{e}= {parent}")
        
        path = self.make_path(path)
        return path
        
    def make_path(self, path):
        way = ""
        x , y = path[0]
        for p in path:
            i , j = p
            if i > x:
                way += "N"
                x = i
            elif i < x:
                way += "E"
                i = x
            elif j > y:
                way += "W"
                j = y
            elif j < y:
                way += "S"
                j = y
        return way


























    #     """BFS-based maze solver (work in progress)."""
    #     start = (0, 0)
    #     end = (10, 10)
    #     queue = []
    #     queue.append(start)
    #     visited = set()
    #     visited.add(end)
    #     parent = {}  # Track path for reconstruction
        
    #     while queue:
    #         cur = queue.pop(0)
    #         if cur == end:
    #             break
    #         for wall in self.next_dirctions(cur, parent, visited):
    #             queue.append(wall)

    # def next_dirctions(self, cur, parent, visited):
    #     """Get valid adjacent cells for pathfinding."""
    #     diractions = []
    #     x, y = cur
    #     if x - 1 >= 0:
    #         if self.cell[x - 1][y].has_wall(Wall.TOP) and not self.cell[x - 1][y].location not in visited:
    #             visited.add(self.cell[x - 1][y].location)
    #             diractions.append(self.cell[x - 1][y].location)
    #             parent[self.cell[x - 1][y].location] = cur

    #     if x + 1 < self.maze.rows:
    #         if self.cell[x + 1][y].has_wall(Wall.BOTTOM) and not self.cell[x + 1][y].location not in visited:
    #             visited.add(self.cell[x + 1][y].location)
    #             diractions.append(self.cell[x + 1][y].location)
    #             parent[self.cell[x + 1][y].location] = cur

    #     if y - 1 >= 0:
    #         if self.cell[x][y - 1].has_wall(Wall.TOP) and not self.cell[x][y - 1].location not in visited:
    #             visited.add(self.cell[x][y - 1].location)
    #             diractions.append(self.cell[x][y - 1].location)
    #             parent[self.cell[x][y - 1].location] = cur

    #     if y + 1 < self.maze.cols:
    #         if self.cell[x][y + 1].has_wall(Wall.TOP) and not self.cell[x][y + 1].location not in visited:
    #             visited.add(self.cell[x][y + 1].location)
    #             diractions.append(self.cell[x][y + 1].location)
    #             parent[self.cell[x][y + 1].location] = cur
        
    #     return diractions


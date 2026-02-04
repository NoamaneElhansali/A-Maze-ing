import time
from mazegen.core import Wall
from typing import Any


class PrimAlgo:
    """
    Class implementing Prim's algorithm for maze generation.

    This class generates a maze using a randomized version of Prim's algorithm.
    It keeps track of visited cells, frontier cells, and handles wall removal
    between adjacent cells. Supports generating perfect and imperfect mazes.

    Attributes:
        width (int): Number of rows in the maze.
        height (int): Number of columns in the maze.
        frontier (list[tuple[int, int, int, int]]): List of frontier cells to
         expand.
        seed (Random): Random number generator instance from the maze object.
        grid (list[list[Any]]): 2D grid representing maze cells.
        start (tuple[int, int]): Starting cell coordinates for the maze
         generation.
        perfect (bool): Flag indicating whether the maze should be perfect.
        draw_grid (Callable[[list[list[Any]]], None]): Function to redraw
          the maze grid.
    """
    def __init__(self, maze: Any) -> None:
        """
        Initialize the PrimAlgo instance with a maze object.

        Args:
            maze (Any): Maze object containing the grid, seed, size, and
              drawing function.
        """
        self.width = maze.rows
        self.height = maze.cols
        self.frontier: list[tuple[int, int, int, int]] = []
        self.seed = maze.seed
        self.grid = maze.matrix
        self.start = self.get_start()
        self.perfect = maze.perfect
        self.draw_grid = maze.draw_grid

    def neighbors(self, x: int, y: int) -> list[tuple[int, int, int, int]]:
        """
        Return the neighboring cells of a given cell in the maze.

        Args:
            x (int): X-coordinate of the current cell.
            y (int): Y-coordinate of the current cell.

        Returns:
            list[tuple[int, int, int, int]]: List of neighbor coordinates as
              (nx, ny, _, _).
        """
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

    def get_start(self) -> tuple[Any, Any]:
        """
        Choose a random starting cell that is not part of a pre-defined
          pattern.

        Returns:
            tuple[int, int]: Coordinates of the starting cell (x, y).
        """
        while True:
            start_x = self.seed.randint(0, self.width - 1)
            start_y = self.seed.randint(0, self.height - 1)
            if not self.grid[start_x][start_y].in_pattern:
                return (start_x, start_y)

    def visited(self, cell: tuple[int, int]) -> None:
        """
        Mark a cell as visited.

        Args:
            cell (tuple[int, int]): Coordinates of the cell to mark visited.
        """
        i, j = cell
        self.grid[i][j].visited = True

    def gen_frontier(self) -> None:
        """
        Initialize the frontier list from the starting cell.

        Adds all neighbors of the starting cell that are not visited or in a
          pattern
        to the frontier list.
        """
        start_x, start_y = self.start
        self.visited(self.start)

        for nx, ny, _, _ in self.neighbors(start_x, start_y):
            if not self.is_visited(nx, ny) and not self.is_in_pattern(nx, ny):
                self.frontier.append((nx, ny, start_x, start_y))

    def is_visited(self, x: int, y: int) -> bool:
        """
        Check if a cell has been visited.

        Args:
            x (int): X-coordinate of the cell.
            y (int): Y-coordinate of the cell.

        Returns:
            bool: True if the cell has been visited, False otherwise.
        """
        return bool(self.grid[x][y].visited)

    def is_in_pattern(self, x: int, y: int) -> bool:
        """
        Check if a cell is part of a predefined pattern.

        Args:
            x (int): X-coordinate of the cell.
            y (int): Y-coordinate of the cell.

        Returns:
            bool: True if the cell is in a pattern, False otherwise.
        """
        return bool(self.grid[x][y].in_pattern)

    def remove_wall_between(self, current_x: int, current_y: int,
                            parent_x: int, parent_y: int) -> None:
        """
        Remove the wall between two adjacent cells.

        Args:
            current_x (int): X-coordinate of the current cell.
            current_y (int): Y-coordinate of the current cell.
            parent_x (int): X-coordinate of the parent cell.
            parent_y (int): Y-coordinate of the parent cell.
        """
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

    def prim_algo(self) -> None:
        """
        Generate the maze using Prim's algorithm.

        Continuously expands cells from the frontier until all reachable cells
        have been visited.
        """
        self.gen_frontier()
        while self.frontier:
            f_idx = self.seed.randint(0, len(self.frontier) - 1)
            x, y, px, py = self.frontier.pop(f_idx)

            if self.is_visited(x, y):
                continue

            self.remove_wall_between(x, y, px, py)

            self.visited((x, y))

            for nx, ny, _, _ in self.neighbors(x, y):
                if not self.is_visited(nx, ny)\
                     and not self.is_in_pattern(nx, ny):
                    self.frontier.append((nx, ny, x, y))

    def generate_maze(self) -> None:
        """
        Generate the maze using Prim's algorithm.

        For imperfect mazes, optionally adds loops after the initial
          generation.
        """
        self.prim_algo()
        if not self.perfect:
            self.loop_for_not_perfect(0.1)

    def loop_for_not_perfect(self, probability: float = 0.1) -> None:
        """
        Add loops to the maze to make it imperfect.

        Randomly removes walls between visited cells based on a given
          probability.

        Args:
            probability (float, optional): Probability to remove a wall.
              Defaults to 0.1.
        """
        for x in range(0, self.width - 1):
            for y in range(0, self.height - 1):
                if self.seed.random() < probability:
                    neighbors = self.neighbors(x, y)
                    nx, ny, _, _ = self.seed.choice(neighbors)
                    if self.is_visited(x, y) and self.is_visited(nx, ny) \
                            and not self.is_in_pattern(x, y) and not \
                            self.is_in_pattern(nx, ny):
                        self.remove_wall_between(x, y, nx, ny)

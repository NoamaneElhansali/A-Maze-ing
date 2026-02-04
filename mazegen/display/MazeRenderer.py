import time
import curses
from mazegen.core import Wall
from typing import Any


class MazeRenderer:
    """
    Handles rendering of the maze and its solution on a curses screen.

    This class is responsible for drawing the maze grid, visualizing the
      solution path,
    displaying predefined patterns, and cycling through color schemes.

    Attributes:
        screen (Any): The Display object containing windows and configuration
          data.
        path (list[tuple[int, int]]): Current solution path being visualized.
        pattern (list[list[int]]): Predefined maze pattern for demonstration.
        colors (list[int]): List of curses color pairs for rendering.
        index_color (int): Current color index in the colors list.
    """
    def __init__(self, screen: Any) -> None:
        """
        Initialize the MazeRenderer with a screen/display object.

        Args:
            screen (Any): Display object that holds windows, grid, and
              configuration.
        """
        self.screen = screen
        self.path: list[tuple[int, int]] = []
        self.pattern = [
            [1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1,
             1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0,
             1, 1, 1, 1],
            [1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1,
             0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0,
             1, 0, 0, 0],
            [1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0,
             0, 0, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0,
             1, 0, 1, 1],
            [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0,
             0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0,
             1, 0, 0, 1],
            [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1,
             1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0,
             1, 1, 1, 1],
        ]
        self.colors = [
            curses.color_pair(9),
            curses.color_pair(1),
            curses.color_pair(6),
            curses.color_pair(7),
        ]
        self.index_color = 0

    def draw_solve(self, path: list[tuple[int, int]], flags: int = 0) -> None:
        """
        Draw the solution path on the maze window.

        Args:
            path (list[tuple[int, int]]): List of cell coordinates
              representing the path.
            flags (int, optional): Flag controlling if drawing should occur.
              Defaults to 0.
        """
        if path:
            self.path = path

        if not (self.screen.statusPanel.status['Solving'] and flags and
                self.path):
            return

        h, w = self.screen.maze_win.getmaxyx()
        top_y = (h - (2 * self.screen.data.HEIGHT)) // 2
        top_x = (w - (4 * self.screen.data.WIDTH)) // 2

        prev = self.screen.data.ENTRY
        for y, x in self.path[1::]:
            scr_y = top_y + y * 2 + 1
            scr_x = top_x + x * 3 + 1
            if (y, x) != self.screen.data.EXIT:
                self.screen.maze_win.addstr(
                    scr_y,
                    scr_x,
                    "██",
                    curses.color_pair(2)
                )

            if prev:
                py, px = prev
                wall_y = top_y + (y * 2 + py * 2) // 2 + 1
                wall_x = top_x + ((x * 3 + px * 3) // 2) + 1
                self.screen.maze_win.addstr(
                    wall_y,
                    wall_x if not y - py == 0 else wall_x + 1 if x - px != 1
                    or (py, px) == self.screen.data.ENTRY else wall_x,
                    "██",
                    curses.color_pair(2)
                )

            prev = (y, x)
            self.screen.maze_win.refresh()
            time.sleep(0.08)

    def reset_solve(self) -> None:
        """
        Erase the current solution path from the maze window.
        """
        h, w = self.screen.maze_win.getmaxyx()
        top_y = (h - (2 * self.screen.data.HEIGHT)) // 2
        top_x = (w - (4 * self.screen.data.WIDTH)) // 2

        prev = self.screen.data.ENTRY
        for y, x in self.path[1:]:
            scr_y = top_y + y * 2 + 1
            scr_x = top_x + x * 3 + 1
            if (y, x) != self.screen.data.EXIT:
                self.screen.maze_win.addstr(
                    scr_y,
                    scr_x,
                    "  ",
                    curses.color_pair(2)
                )

            if prev:
                py, px = prev
                wall_y = top_y + (y + py) + 1
                wall_x = top_x + ((x * 3 + px * 3) // 2) + 1

                self.screen.maze_win.addstr(
                    wall_y,
                    wall_x if not y - py == 0 else wall_x + 1 if x - px != 1
                    or (py, px) == self.screen.data.ENTRY else wall_x,
                    "  ",
                    curses.color_pair(2)
                )

            prev = (y, x)
            self.screen.maze_win.refresh()
            time.sleep(0.008)

    def show_pattern(self) -> None:
        """
        Display the predefined maze pattern on the main screen.
        """
        h_maze, w_maze = self.screen.stdscr.getmaxyx()
        top_x = (h_maze - 5) // 2
        top_y = (w_maze - 48) // 2

        for i, x in enumerate(self.pattern):
            for j, y in enumerate(x):
                if y == 0:
                    self.screen.stdscr.addstr(i + top_x, j + top_y, "  ")
                else:
                    self.screen.stdscr.addstr(i + top_x, j + top_y, "██",
                                              curses.color_pair(1))

    def next_color(self) -> None:
        """
        Switch to the next color in the color palette and redraw the maze.
        """
        self.index_color = (self.index_color + 1) % len(self.colors)
        self.reset_solve()
        self.draw_grid(self.screen.grid)

    def draw_grid(self, grid: list[list[Any]]) -> None:
        """
        Draw the current maze grid on the maze window.

        Args:
            grid (list[list[Any]]): 2D list representing the maze cells.
        """
        h, w = self.screen.maze_win.getmaxyx()
        top_y = (h - (2 * self.screen.data.HEIGHT)) // 2
        top_x = (w - (4 * self.screen.data.WIDTH)) // 2
        i = 0
        color = self.colors[self.index_color]
        for pp, row in enumerate(self.screen.grid):
            j = 0
            for p, cell in enumerate(row):
                if cell.has_wall(Wall.TOP):
                    self.screen.maze_win.addstr(top_y + i, j + top_x, "████",
                                                color)
                else:
                    draw_left = (
                        p == 0
                        or cell.has_wall(Wall.LEFT)
                        or (pp > 0 and grid[pp - 1][p].has_wall(Wall.LEFT))
                        or (p > 0 and grid[pp][p - 1].has_wall(Wall.TOP))
                        )

                    self.screen.maze_win.addstr(top_y + i, j + top_x, "█"
                                                if draw_left else " ",
                                                color)
                    self.screen.maze_win.addstr(top_y + i, j + top_x + 1,
                                                "   ")
                    draw_right = (
                        p == len(row) - 1
                        or cell.has_wall(Wall.RIGHT)
                        or (pp > 0 and grid[pp - 1][p].has_wall(Wall.RIGHT))
                        or (p > 0 and grid[pp][p + 1].has_wall(Wall.TOP))
                            )
                    self.screen.maze_win.addstr(i + top_y, j + top_x + 3, "█"
                                                if draw_right else " ",
                                                color)

                if cell.has_wall(Wall.LEFT):
                    self.screen.maze_win.addstr(top_y + i + 1, j + top_x, "█",
                                                color)
                else:
                    self.screen.maze_win.addstr(top_y + i + 1, j + top_x, " ")

                if cell.paint:
                    self.screen.maze_win.addstr(
                        i + top_y + 1, j + top_x + 1, "██",
                        curses.color_pair(5) | curses.A_DIM
                        )

                if cell.has_wall(Wall.RIGHT):
                    self.screen.maze_win.addstr(top_y + i + 1, j + top_x + 3,
                                                "█", color)
                else:
                    self.screen.maze_win.addstr(top_y + i + 1, j + top_x + 3,
                                                " ")

                if cell.has_wall(Wall.BOTTOM):
                    self.screen.maze_win.addstr(top_y + i + 2, j + top_x,
                                                "████", color)
                else:
                    draw_left = (
                        p == 0
                        or cell.has_wall(Wall.LEFT)
                        or (pp < len(grid) - 1
                            and grid[pp + 1][p].has_wall(Wall.LEFT))
                        or (p > 0 and grid[pp][p - 1].has_wall(Wall.TOP))
                        )

                    self.screen.maze_win.addstr(top_y + i + 2, j + top_x, "█"
                                                if draw_left else " ",
                                                color)
                    self.screen.maze_win.addstr(top_y + i + 2, j + top_x + 1,
                                                "   ")
                    draw_right = (
                        p == len(row) - 1
                        or cell.has_wall(Wall.RIGHT)
                        or (pp < len(grid) - 1
                            and grid[pp + 1][p].has_wall(Wall.RIGHT))
                        or (pp > 0 and grid[pp][p + 1].has_wall(Wall.TOP))
                            )
                    self.screen.maze_win.addstr(top_y + i + 2, j + top_x + 3,
                                                "█" if draw_right else " ",
                                                color)
                if (pp, p) == self.screen.data.ENTRY:
                    self.screen.maze_win.addstr(
                        i + top_y + 1, j + top_x + 1, "██",
                        curses.color_pair(3) | curses.A_DIM
                        )
                if (pp, p) == self.screen.data.EXIT:
                    self.screen.maze_win.addstr(
                        i + top_y + 1, j + top_x + 1, "██",
                        curses.color_pair(4) | curses.A_DIM
                        )
                j += 3
            i += 2
        self.screen.maze_win.refresh()

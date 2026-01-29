import time
import curses
from core.enums import Wall


class MazeRenderer:
    def __init__(self, screen):
        self.screen = screen
        self.path = []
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

    def draw_solve(self, path=None, flags: int = 0):
        if path:
            self.path = path

        if not (self.screen.status['Solving'] and flags and self.path):
            return

        h, w = self.screen.maze_win.getmaxyx()
        top_y = (h - (2 * self.screen.data.HEIGHT)) // 2
        top_x = (w - (4 * self.screen.data.WIDTH)) // 2

        prev = None
        for y, x in self.path:
            scr_y = top_y + y * 2 + 1
            scr_x = top_x + x * 3 + 1

            self.screen.maze_win.addstr(
                scr_y,
                scr_x,
                "██",
                curses.color_pair(2)
            )

            if prev:
                py, px = prev
                wall_y = top_y + (y + py) + 1
                wall_x = top_x + ((x * 3 + px * 3) // 2) + 1

                self.screen.maze_win.addstr(
                    wall_y,
                    wall_x,
                    "██",
                    curses.color_pair(2)
                )

            prev = (y, x)
            self.screen.maze_win.refresh()
            time.sleep(0.08)

    def reset_solve(self):
        h, w = self.screen.maze_win.getmaxyx()
        top_y = (h - (2 * self.screen.data.HEIGHT)) // 2
        top_x = (w - (4 * self.screen.data.WIDTH)) // 2

        prev = None
        for y, x in self.path:
            scr_y = top_y + y * 2 + 1
            scr_x = top_x + x * 3 + 1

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
                    wall_x,
                    "  ",
                    curses.color_pair(2)
                )

            prev = (y, x)
            self.screen.maze_win.refresh()
            time.sleep(0.08)

    def show_pattern(self):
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

    def draw_grid(self, grid):
        h, w = self.screen.maze_win.getmaxyx()
        top_y = (h - (2 * self.screen.data.HEIGHT)) // 2
        top_x = (w - (4 * self.screen.data.WIDTH)) // 2
        i = 0
        for pp, row in enumerate(self.screen.grid):
            j = 0
            for p, cell in enumerate(row):
                if cell.has_wall(Wall.TOP):
                    self.screen.maze_win.addstr(top_y + i, j + top_x, "████")    
                else:
                    draw_left = (
                        p == 0
                        or cell.has_wall(Wall.LEFT)
                        or (pp > 0 and grid[pp - 1][p].has_wall(Wall.LEFT))
                        )

                    self.screen.maze_win.addstr(top_y + i, j + top_x, "█" if draw_left else " ")
                    self.screen.maze_win.addstr(top_y + i, j + top_x + 1, "   ")
                    draw_right = (
                        p == len(row) - 1
                        or cell.has_wall(Wall.RIGHT)
                        or (pp > 0 and grid[pp - 1][p].has_wall(Wall.RIGHT))
                            )
                    self.screen.maze_win.addstr(i + top_y, j + top_x + 3, "█" if draw_right else " ")

                if cell.has_wall(Wall.LEFT):
                    self.screen.maze_win.addstr(top_y + i + 1, j + top_x, "█")         
                else:
                    self.screen.maze_win.addstr(top_y + i + 1, j + top_x, " ")

                if cell.paint:
                    self.screen.maze_win.addstr(
                        i + top_y + 1, j + top_x + 1, "██",
                        curses.color_pair(1) | curses.A_DIM
                        )
                # if cell.location in path:
                #     self.screen.maze_win.addstr(i + 1, j + 1, "███", curses.color_pair(1))

                if cell.has_wall(Wall.RIGHT):
                    self.screen.maze_win.addstr(top_y + i + 1, j + top_x + 3, "█")
                else:
                    self.screen.maze_win.addstr(top_y + i + 1, j + top_x + 3, " ")

                if cell.has_wall(Wall.BOTTOM):
                    self.screen.maze_win.addstr(top_y + i + 2, j + top_x, "████")
                else:
                    draw_left = (
                        p == 0
                        or cell.has_wall(Wall.LEFT)
                        or (pp < len(grid) - 1 and grid[pp + 1][p].has_wall(Wall.LEFT))
                        )

                    self.screen.maze_win.addstr(top_y + i + 2, j + top_x, "█" if draw_left else " ")
                    self.screen.maze_win.addstr(top_y + i + 2, j + top_x + 1, "   ")
                    draw_right = (
                        p == len(row) - 1
                        or cell.has_wall(Wall.RIGHT)
                        or (pp < len(grid) - 1 and grid[pp + 1][p].has_wall(Wall.RIGHT))
                            )
                    self.screen.maze_win.addstr(top_y + i + 2, j + top_x + 3, "█" if draw_right else " ")

                j += 3
            i += 2
        i = 0
        self.screen.maze_win.refresh()

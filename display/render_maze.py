import curses
import sys
from core.enums import Wall
from maze.maze import Maze
from input_output.output_file import maze_info
import time
from .InputController import InputController
from .MazeRenderer import MazeRenderer


class Display:
    def __init__(self, matrix, data, stdscr):
        self.matrix = matrix
        self.grid = []
        self.stdscr = stdscr
        self.maze_win = None
        self.outout_maze_win = None
        self.status_win = None
        self.control_win = None
        self.inputController = InputController(self)
        self.mazeRenderer = MazeRenderer(self)
        self.data = data
        # self.path = []
        self.status = {
            'Algo': getattr(data, 'ALGO', None),
            'Solving': False,
            'Action': None,
            'Perfect': getattr(data, 'PERFECT', True)
        }
        # self.pattern = [
        #     [1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1,
        #      1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0,
        #      1, 1, 1, 1],
        #     [1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1,
        #      0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0,
        #      1, 0, 0, 0],
        #     [1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0,
        #      0, 0, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0,
        #      1, 0, 1, 1],
        #     [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0,
        #      0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0,
        #      1, 0, 0, 1],
        #     [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1,
        #      1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0,
        #      1, 1, 1, 1],
        # ]

    def create_win(self, height: int, width: int, x: int, y: int):
        return self.stdscr.subwin(height, width, x, y)

    def generate_new_grid(self):
        self.matrix.reset_matrix()
        self.grid = self.matrix.generate_grid()

    def create_new_maze(self, algo):
        self.generate_new_grid()
        maze = Maze(self.grid, self.data, self.mazeRenderer.draw_grid, self.mazeRenderer.draw_solve)
        maze.create_maze(algo)
        self.run_solve_algo(maze)

    # def reset_solve(self):
    #     h, w = self.maze_win.getmaxyx()
    #     top_y = (h - (2 * self.data.HEIGHT)) // 2
    #     top_x = (w - (4 * self.data.WIDTH)) // 2

    #     prev = None
    #     for y, x in self.path:
    #         scr_y = top_y + y * 2 + 1
    #         scr_x = top_x + x * 3 + 1

    #         self.maze_win.addstr(
    #             scr_y,
    #             scr_x,
    #             "  ",
    #             curses.color_pair(2)
    #         )

    #         if prev:
    #             py, px = prev
    #             wall_y = top_y + (y + py) + 1
    #             wall_x = top_x + ((x * 3 + px * 3) // 2) + 1

    #             self.maze_win.addstr(
    #                 wall_y,
    #                 wall_x,
    #                 "  ",
    #                 curses.color_pair(2)
    #             )

    #         prev = (y, x)
    #         self.maze_win.refresh()
    #         time.sleep(0.08)
    
    # def draw_solve(self, path=None, flags: int = 0):
    #     if path:
    #         self.path = path

    #     if not (self.status['Solving'] and flags and self.path):
    #         return

    #     h, w = self.maze_win.getmaxyx()
    #     top_y = (h - (2 * self.data.HEIGHT)) // 2
    #     top_x = (w - (4 * self.data.WIDTH)) // 2

    #     prev = None
    #     for y, x in self.path:
    #         scr_y = top_y + y * 2 + 1
    #         scr_x = top_x + x * 3 + 1

    #         self.maze_win.addstr(
    #             scr_y,
    #             scr_x,
    #             "██",
    #             curses.color_pair(2)
    #         )

    #         if prev:
    #             py, px = prev
    #             wall_y = top_y + (y + py) + 1
    #             wall_x = top_x + ((x * 3 + px * 3) // 2) + 1

    #             self.maze_win.addstr(
    #                 wall_y,
    #                 wall_x,
    #                 "██",
    #                 curses.color_pair(2)
    #             )

    #         prev = (y, x)
    #         self.maze_win.refresh()
    #         time.sleep(0.08)



    def create_screen(self):
        h, w = self.stdscr.getmaxyx()

        w_screen_maze = int(w * 0.8)
        h_screen_maze = int(h * 0.8)
        self.maze_win = self.create_win(h_screen_maze, w_screen_maze, 0, 0)

        w_screen_out_maze = w - w_screen_maze
        self.outout_maze_win = self.create_win(h,
                                               w_screen_out_maze, 0,
                                               w_screen_maze)

        w_screen_control = int(w_screen_maze * 0.7)
        h_screen_control = h - h_screen_maze
        self.control_win = self.create_win(h_screen_control, w_screen_control,
                                           h_screen_maze, 0)

        w_screen_status = w_screen_maze - w_screen_control
        self.status_win = self.create_win(h_screen_control, w_screen_status,
                                          h_screen_maze, w_screen_control)

    # def show_pattern(self):
    #     h_maze, w_maze = self.stdscr.getmaxyx()
    #     top_x = (h_maze - 5) // 2
    #     top_y = (w_maze - 48) // 2

    #     for i, x in enumerate(self.pattern):
    #         for j, y in enumerate(x):
    #             if y == 0:
    #                 self.stdscr.addstr(i + top_x, j + top_y, "  ")
    #             else:
    #                 self.stdscr.addstr(i + top_x, j + top_y, "██",
    #                                    curses.color_pair(1))

    def show_message_help(self):
        h, w = self.maze_win.getmaxyx()
        self.maze_win.addstr(h // 3 + 1, w // 3 + 6, "=== HELP MENU ===")
        algo = self.status['Algo'] if self.status['Algo'] else '...'
        self.maze_win.addstr(h // 3 + 3, w // 3 + 5,
                             f"Choose Algorithm : {algo}")
        action = self.status['Action'] if self.status['Action'] else '...'
        self.maze_win.addstr(h // 3 + 4, w // 3 + 5,
                             f"Choose Action    : {action}")
        solving = "YES" if self.status['Solving'] else 'NO'
        self.maze_win.addstr(h // 3 + 5, w // 3 + 5,
                             f"Solving ?         : {solving}")
        perfect = "YES" if self.status['Perfect'] else 'NO'
        self.maze_win.addstr(h // 3 + 6, w // 3 + 5,
                             f"Perfect ?         : {perfect}")
        self.maze_win.addstr(h // 3 + 8, w // 4,
                             ("Use arrow keys to change, Enter to confirm, "
                              "Q to quit."))
        self.maze_win.refresh()

    # def draw_grid(self, grid):

    #     h, w = self.maze_win.getmaxyx()
    #     top_x = w // 15
    #     top_y = h // 15

    #     i = 0
    #     for row in self.grid:
    #         j = 0
    #         for cell in row:
    #             # self.maze_win.addstr(i + top_y, j + top_x,
    #             #                      "█████" if cell.has_wall(Wall.TOP)
    #             #                      else "█   █")
    #             if cell.has_wall(Wall.TOP):
    #                 self.maze_win.addstr(i + top_y, j + top_x, "━━━")

    #             self.maze_win.addstr(i + top_y + 1, j + top_x,
    #                                  "┃" if cell.has_wall(Wall.LEFT)
    #                                  else " ")

    #             if cell.paint:
    #                 self.maze_win.addstr(i + top_y + 1, j + top_x + 1, "█",
    #                                      curses.color_pair(1) | curses.A_DIM)

    #             self.maze_win.addstr(i + top_y + 1, j + top_x + 4,
    #                                  "┃" if cell.has_wall(Wall.RIGHT) else " ")

    #             # self.maze_win.addstr(i + top_y + 2, j + top_x, "━━━"
    #             #                      if cell.has_wall(Wall.BOTTOM)
    #             #                      else "█   █")
    #             if cell.has_wall(Wall.BOTTOM):
    #                 self.maze_win.addstr(i + top_y + 2, j + top_x, "━━━")

    #             j += 3
    #         i += 2
    #
    #      self.maze_win.refresh()

    # def draw_grid(self, grid):
    #     h, w = self.maze_win.getmaxyx()
    #     top_y = (h - (2 * self.data.HEIGHT)) // 2
    #     top_x = (w - (4 * self.data.WIDTH)) // 2
    #     i = 0
    #     for y, row in enumerate(self.grid):
    #         j = 0
    #         for x, cell in enumerate(row):

    #             if cell.has_wall(Wall.TOP):
    #                 self.maze_win.addstr(top_y + i, top_x + j, "████")
    #             else:
    #                 if x == 0 or row[x - 1].has_wall(Wall.RIGHT):
    #                     self.maze_win.addstr(top_y + i, top_x + j, "█")

    #                 if x == len(row) - 1 or row[x + 1].has_wall(Wall.LEFT):
    #                     self.maze_win.addstr(top_y + i, top_x + j + 1, "  █")

    #             if cell.has_wall(Wall.LEFT):
    #                 self.maze_win.addstr(top_y + i + 1, top_x + j, "█")
    #             else:
    #                 self.maze_win.addstr(top_y + i + 1, top_x + j, " ")

    #             if cell.has_wall(Wall.RIGHT):
    #                 self.maze_win.addstr(top_y + i + 1, top_x + j + 3, "█")
    #             else:
    #                 self.maze_win.addstr(top_y + i + 1, top_x + j + 3, " ")
    #             if cell.paint:
    #                 self.maze_win.addstr(
    #                     top_y + i + 1, top_x + j + 1, "██",
    #                     curses.color_pair(1)
    #                 )

    #             if cell.has_wall(Wall.BOTTOM):
    #                 self.maze_win.addstr(top_y + i + 2, top_x + j, "████")
    #             else:
    #                 if x == 0 or row[x - 1].has_wall(Wall.RIGHT):
    #                     self.maze_win.addstr(top_y + i + 2, top_x + j, "█")

    #                 if x == len(row) - 1 or row[x + 1].has_wall(Wall.LEFT):
    #                     self.maze_win.addstr(top_y + i + 2, top_x + j + 1, "  █")

    #             j += 3
    #         i += 2

    #     self.maze_win.refresh()

    # def draw_grid(self, grid):
    #     h, w = self.maze_win.getmaxyx()
    #     top_y = (h - (2 * self.data.HEIGHT)) // 2
    #     top_x = (w - (4 * self.data.WIDTH)) // 2
    #     i = 0
    #     for pp, row in enumerate(self.grid):
    #         j = 0
    #         for p, cell in enumerate(row):
    #             if cell.has_wall(Wall.TOP):
    #                 self.maze_win.addstr(top_y + i, j + top_x, "████")    
    #             else:
    #                 draw_left = (
    #                     p == 0
    #                     or cell.has_wall(Wall.LEFT)
    #                     or (pp > 0 and grid[pp - 1][p].has_wall(Wall.LEFT))
    #                     )

    #                 self.maze_win.addstr(top_y + i, j + top_x, "█" if draw_left else " ")
    #                 self.maze_win.addstr(top_y + i, j + top_x + 1, "   ")
    #                 draw_right = (
    #                     p == len(row) - 1
    #                     or cell.has_wall(Wall.RIGHT)
    #                     or (pp > 0 and grid[pp - 1][p].has_wall(Wall.RIGHT))
    #                         )
    #                 self.maze_win.addstr(i + top_y, j + top_x + 3, "█" if draw_right else " ")

    #             if cell.has_wall(Wall.LEFT):
    #                 self.maze_win.addstr(top_y + i + 1, j + top_x, "█")         
    #             else:
    #                 self.maze_win.addstr(top_y + i + 1, j + top_x, " ")

    #             if cell.paint:
    #                 self.maze_win.addstr(
    #                     i + top_y + 1, j + top_x + 1, "██",
    #                     curses.color_pair(1) | curses.A_DIM
    #                     )
    #             # if cell.location in path:
    #             #     self.maze_win.addstr(i + 1, j + 1, "███", curses.color_pair(1))

    #             if cell.has_wall(Wall.RIGHT):
    #                 self.maze_win.addstr(top_y + i + 1, j + top_x + 3, "█")
    #             else:
    #                 self.maze_win.addstr(top_y + i + 1, j + top_x + 3, " ")

    #             if cell.has_wall(Wall.BOTTOM):
    #                 self.maze_win.addstr(top_y + i + 2, j + top_x, "████")
    #             else:
    #                 draw_left = (
    #                     p == 0
    #                     or cell.has_wall(Wall.LEFT)
    #                     or (pp < len(grid) - 1 and grid[pp + 1][p].has_wall(Wall.LEFT))
    #                     )

    #                 self.maze_win.addstr(top_y + i + 2, j + top_x, "█" if draw_left else " ")
    #                 self.maze_win.addstr(top_y + i + 2, j + top_x + 1, "   ")
    #                 draw_right = (
    #                     p == len(row) - 1
    #                     or cell.has_wall(Wall.RIGHT)
    #                     or (pp < len(grid) - 1 and grid[pp + 1][p].has_wall(Wall.RIGHT))
    #                         )
    #                 self.maze_win.addstr(top_y + i + 2, j + top_x + 3, "█" if draw_right else " ")

    #             j += 3
    #         i += 2
    #     i = 0
    #     self.maze_win.refresh()

    def screen_maze(self, flags):
        if flags == 3:
            self.mazeRenderer.draw_solve(self.mazeRenderer.path, 1)
            return
        self.maze_win.clear()
        self.maze_win.box()
        if flags == 0:
            self.maze_win.clear()
            self.mazeRenderer.show_pattern()
        # if flags == 1:
        #     self.show_message_help()
        if flags == 2:
            self.create_new_maze(self.status['Algo'])
            self.mazeRenderer.draw_grid(self.grid)
            self.show_output(self.data.OUTPUT_FILE)
            self.outout_maze_win.refresh()
        if flags == 4:
            self.generate_new_grid()
            self.mazeRenderer.draw_grid(self.grid)
        self.maze_win.refresh()

    def run_solve_algo(self, maze):
        path = maze.solve_maze()
        hex = maze_info(self.grid)
        h = hex.to_hex()
        hex.print_to_file(h, self.data.ENTRY, self.data.EXIT, path)

    def show_output(self, file):
        h, w = self.outout_maze_win.getmaxyx()
        self.outout_maze_win.addstr(0, w // 3, " OUTPUT-MAZE ")
        with open(file, "r") as f:
            i = 2
            step = w - 6
            for x in f.readlines():
                line = x[0:len(x) - 1]
                for j in range(0, len(line), step):
                    self.outout_maze_win.addstr(i, 3, f"{line[j:j + step]}")
                    i += 1

    def screen_output_maze(self):
        self.outout_maze_win.box()
        self.show_output(self.data.OUTPUT_FILE)

    def show_status(self):
        self.status_win.clear()
        self.status_win.box()
        h, w = self.status_win.getmaxyx()
        self.status_win.addstr(0, w // 2 - 4, " STATUS ", curses.A_BOLD)
        x_algo = w // 4
        self.status_win.addstr(2, x_algo,
                               f"Algo   :       {self.status['Algo']}",
                               curses.A_BOLD)

        self.status_win.addstr(4, x_algo,
                               (f"Solving:       {self.status['Solving']}"),
                               curses.A_BOLD)

        self.status_win.addstr(6, x_algo,
                               f"Perfect:       {self.status['Perfect']}",
                               curses.A_BOLD)

        self.status_win.addstr(8, x_algo,
                               f"Action :       {self.status['Action']}",
                               curses.A_BOLD)

    # def show_control(self):
    #     h, w = self.control_win.getmaxyx()
    #     self.control_win.addstr(0, w // 2 - 5, " CONTROLS ")
    #     w_chunks = w // 6
    #     self.control_win.addstr(h // 4, w_chunks, "Algorithm:", curses.A_BOLD)
    #     self.control_win.addstr(h // 4 + 2, w_chunks, "[1] DFS")
    #     self.control_win.addstr(h // 4 + 3, w_chunks, "[2] Prim's")

    #     self.control_win.addstr(h // 4, w_chunks * 2, "Actions:",
    #                             curses.A_BOLD)
    #     self.control_win.addstr(h // 4 + 2, w_chunks * 2, "[G] Generate")
    #     self.control_win.addstr(h // 4 + 3, w_chunks * 2, "[S] Solve")
    #     self.control_win.addstr(h // 4 + 4, w_chunks * 2, "[R] Reset Grid")
    #     self.control_win.addstr(h // 4 + 5, w_chunks * 2, "[Q] Quit")
    #     self.control_win.addstr(h // 4 + 5, w_chunks * 2, "[↵] Show")

    #     self.control_win.addstr(h // 4, w_chunks * 3, "Solving:",
    #                             curses.A_BOLD)
    #     self.control_win.addstr(h // 4 + 2, w_chunks * 3, "[Y] Yes")
    #     self.control_win.addstr(h // 4 + 3, w_chunks * 3, "[N] NO")
    #     self.control_win.addstr(h // 4 + 4, w_chunks * 3, "[D] Reset Solve")

    #     self.control_win.addstr(h // 4, w_chunks * 4, "Perfect:",
    #                             curses.A_BOLD)
    #     self.control_win.addstr(h // 4 + 2, w_chunks * 4, "[O] Yes")
    #     self.control_win.addstr(h // 4 + 3, w_chunks * 4, "[X] NO")

    def screen_status(self):
        self.status_win.box()
        _, w = self.status_win.getmaxyx()
        self.show_status()

    # def screen_control(self):
    #     self.control_win.box()
    #     self.show_control()

    # def controle(self, key):
    #     status = {
    #         ord('1'): lambda: self.status.update({'Algo': 'DFS'}),
    #         ord('2'): lambda: self.status.update({'Algo': 'PRIM'}),
    #         ord('q'): lambda: sys.exit("[Finished] successfully"),
    #         ord('Q'): lambda: sys.exit("[Finished] successfully"),
    #         ord('g'): lambda: (self.status.update({'Action': 'GENERATE'}),
    #                            self.screen_maze(2)),
    #         ord('G'): lambda: (self.status.update({'Action': 'GENERATE'}),
    #                            self.screen_maze(2)),
    #         ord('s'): lambda: (self.screen_maze(3),
    #                            self.status.update({'Action': 'SOLVING'})),
    #         ord('S'): lambda: (self.screen_maze(3),
    #                            self.status.update({'Action': 'SOLVING'})),
    #         ord('r'): lambda: (self.generate_new_grid(),
    #                            self.screen_maze(4),
    #                            self.status.update({'Action': 'RESET'})),
    #         ord('R'): lambda: (self.generate_new_grid(),
    #                            self.screen_maze(4),
    #                            self.status.update({'Action': 'RESET'})),
    #         ord('d'): lambda: self.reset_solve(),
    #         ord('D'): lambda: self.reset_solve(),
    #         ord('y'): lambda: self.status.update({'Solving': True}),
    #         ord('Y'): lambda: self.status.update({'Solving': True}),
    #         ord('n'): lambda: self.status.update({'Solving': False}),
    #         ord('N'): lambda: self.status.update({'Solving': False}),
    #         ord('o'): lambda: (self.status.update({'Perfect': True}),
    #                            setattr(self.data, 'PERFECT', True)),
    #         ord('O'): lambda: (self.status.update({'Perfect': True}),
    #                            setattr(self.data, 'PERFECT', True)),
    #         ord('x'): lambda: (self.status.update({'Perfect': False}),
    #                            setattr(self.data, 'PERFECT', False)),
    #         ord('X'): lambda: (self.status.update({'Perfect': False}),
    #                            setattr(self.data, 'PERFECT', False)),
    #         ord('\n'): lambda: self.screen_maze(4)
    #     }
    #     if key in status:
    #         status[key]()
    #         # if key not in (ord('q'), ord('Q'), ord('\n'), ord('s'), ord('S'), ord('r'), ord('R')):
    #         #     self.screen_maze(1)
    #         self.show_status()
    #         self.status_win.refresh()

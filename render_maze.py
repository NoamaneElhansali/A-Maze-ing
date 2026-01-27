import curses
import sys
from enums import Wall
from maze import Maze


class Display:
    def __init__(self, matrix, data, stdscr):
        self.matrix = matrix
        self.grid = []
        self.stdscr = stdscr
        self.maze_win = None
        self.outout_maze_win = None
        self.status_win = None
        self.data = data
        self.status = {
            'Algo': getattr(data, 'ALGO', None),
            'Solving': False,
            'Action': None,
            'Perfect': getattr(data, 'PERFECT', True)
        }
        self.control_win = None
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

    def create_win(self, height: int, width: int, x: int, y: int):
        return self.stdscr.subwin(height, width, x, y)

    def generate_new_grid(self):
        self.matrix.reset_matrix()
        return self.matrix.generate_grid()

    def create_new_maze(self, algo):
        self.grid = self.generate_new_grid()
        maze = Maze(self.grid, self.data, self.draw_grid)
        maze.create_maze(algo)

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

    def show_pattern(self):
        h_maze, w_maze = self.stdscr.getmaxyx()
        top_x = (h_maze - 5) // 2
        top_y = (w_maze - 48) // 2

        for i, x in enumerate(self.pattern):
            for j, y in enumerate(x):
                if y == 0:
                    self.stdscr.addstr(i + top_x, j + top_y, "  ")
                else:
                    self.stdscr.addstr(i + top_x, j + top_y, "██",
                                       curses.color_pair(1))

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

    def status_valid(self):
        return self.status['Algo'] and self.status['Action'] == "GENERATE"

    def draw_grid(self, grid):

        h, w = self.maze_win.getmaxyx()
        top_x = w // 15
        top_y = h // 15

        i = 0
        for row in self.grid:
            j = 0
            for cell in row:
                self.maze_win.addstr(i + top_y, j + top_x,
                                     "█████" if cell.has_wall(Wall.TOP)
                                     else "█   █")

                self.maze_win.addstr(i + top_y + 1, j + top_x,
                                     "█" if cell.has_wall(Wall.LEFT)
                                     else " ")

                if cell.paint:
                    self.maze_win.addstr(i + top_y + 1, j + top_x + 1, "███",
                                         curses.color_pair(1) | curses.A_DIM)

                self.maze_win.addstr(i + top_y + 1, j + top_x + 4,
                                     "█" if cell.has_wall(Wall.RIGHT) else " ")

                self.maze_win.addstr(i + top_y + 2, j + top_x, "█████"
                                     if cell.has_wall(Wall.BOTTOM)
                                     else "█   █")

                j += 5
            i += 2
        self.maze_win.refresh()

    def screen_maze(self, flags):
        self.maze_win.clear()
        self.maze_win.box()
        if flags == 0:
            self.maze_win.clear()
            self.show_pattern()
        if flags == 1:
            self.show_message_help()
        if flags == 2 and self.status_valid():
            self.create_new_maze(self.status['Algo'])
            self.draw_grid(self.grid)
        self.maze_win.refresh()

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
        self.show_output("output_maze.txt")

    def show_status(self):
        h, w = self.status_win.getmaxyx()
        self.status_win.addstr(0, w // 2 - 4, " STATUS ", curses.A_BOLD)
        x_algo = w // 4
        self.status_win.addstr(2, x_algo,
                               f"Algo:          {self.status['Algo']}",
                               curses.A_BOLD)

        self.status_win.addstr(4, x_algo,
                               (f"Solving:       {self.status['Solving']}"),
                               curses.A_BOLD)

        self.status_win.addstr(6, x_algo,
                               f"Perfect:       {self.status['Perfect']}",
                               curses.A_BOLD)

    def show_control(self):
        h, w = self.control_win.getmaxyx()
        self.control_win.addstr(0, w // 2 - 5, " CONTROLS ")
        w_chunks = w // 6
        self.control_win.addstr(h // 4, w_chunks, "Algorithm:", curses.A_BOLD)
        self.control_win.addstr(h // 4 + 2, w_chunks, "[1] DFS")
        self.control_win.addstr(h // 4 + 3, w_chunks, "[2] Prim's")

        self.control_win.addstr(h // 4, w_chunks * 2, "Actions:",
                                curses.A_BOLD)
        self.control_win.addstr(h // 4 + 2, w_chunks * 2, "[G] Generate")
        self.control_win.addstr(h // 4 + 3, w_chunks * 2, "[S] Solve")
        self.control_win.addstr(h // 4 + 4, w_chunks * 2, "[R] Reset")
        self.control_win.addstr(h // 4 + 5, w_chunks * 2, "[Q] Quit")

        self.control_win.addstr(h // 4, w_chunks * 3, "Solving:",
                                curses.A_BOLD)
        self.control_win.addstr(h // 4 + 2, w_chunks * 3, "[Y] Yes")
        self.control_win.addstr(h // 4 + 3, w_chunks * 3, "[N] NO")

        self.control_win.addstr(h // 4, w_chunks * 4, "Perfect:",
                                curses.A_BOLD)
        self.control_win.addstr(h // 4 + 2, w_chunks * 4, "[O] Yes")
        self.control_win.addstr(h // 4 + 3, w_chunks * 4, "[X] NO")

    def screen_status(self):
        self.status_win.box()
        _, w = self.status_win.getmaxyx()
        self.show_status()

    def screen_control(self):
        self.control_win.box()
        self.show_control()

    def controle(self, key):
        status = {
            ord('1'): lambda: self.status.update({'Algo': 'DFS'}),
            ord('2'): lambda: self.status.update({'Algo': 'PRIM'}),
            ord('q'): lambda: sys.exit("[Finished] successfully"),
            ord('Q'): lambda: sys.exit("[Finished] successfully"),
            ord('g'): lambda: self.status.update({'Action': 'GENERATE'}),
            ord('G'): lambda: self.status.update({'Action': 'GENERATE'}),
            ord('s'): lambda: self.status.update({'Action': 'SOLVE'}),
            ord('S'): lambda: self.status.update({'Action': 'SOLVE'}),
            ord('r'): lambda: self.status.update({'Action': 'RESET'}),
            ord('R'): lambda: self.status.update({'Action': 'RESET'}),
            ord('y'): lambda: self.status.update({'Solving': True}),
            ord('Y'): lambda: self.status.update({'Solving': True}),
            ord('n'): lambda: self.status.update({'Solving': False}),
            ord('N'): lambda: self.status.update({'Solving': False}),
            ord('o'): lambda: (self.status.update({'Perfect': True}),
                               setattr(self.data, 'PERFECT', True)),
            ord('O'): lambda: (self.status.update({'Perfect': True}),
                               setattr(self.data, 'PERFECT', True)),
            ord('x'): lambda: (self.status.update({'Perfect': False}),
                               setattr(self.data, 'PERFECT', False)),
            ord('X'): lambda: (self.status.update({'Perfect': False}),
                               setattr(self.data, 'PERFECT', False)),
            ord('\n'): lambda: self.screen_maze(2)
        }
        if key in status:
            status[key]()
            if key not in (ord('q'), ord('Q'), ord('\n')):
                self.screen_maze(1)

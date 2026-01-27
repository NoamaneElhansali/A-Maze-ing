import curses
import sys


class Display:
    def __init__(self, maze, stdscr):
        self.maze = maze
        self.stdscr = stdscr
        self.maze_win = None
        self.outout_maze_win = None
        self.status_win = None
        self.status = {
            'Algo': None,
            'Solving': False,
            'Action': None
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

    def create_screen(self):
        h, w = self.stdscr.getmaxyx()

        w_screen_maze = int(w * 0.7)
        h_screen_maze = int(h * 0.6)
        self.maze_win = self.create_win(h_screen_maze, w_screen_maze, 0, 0)

        w_screen_out_maze = w - w_screen_maze
        self.outout_maze_win = self.create_win(h,
                                               w_screen_out_maze, 0,
                                               w_screen_maze)

        w_screen_status = int(w * 0.7)
        h_screen_status = int((h - h_screen_maze) * 0.3)
        self.status_win = self.create_win(h_screen_status, w_screen_status,
                                          h_screen_maze, 0)
        w_screen_control = int(w * 0.7)
        h_screen_control = h - h_screen_maze - h_screen_status
        self.control_win = self.create_win(h_screen_control, w_screen_control,
                                           h_screen_maze + h_screen_status, 0)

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
                             f"Solving?         : {solving}")
        self.maze_win.addstr(h // 3 + 7, w // 4,
                             ("Use arrow keys to change, Enter to confirm, "
                              "Q to quit."))
        self.maze_win.refresh()

    def screen_maze(self, flags):
        self.maze_win.clear()
        self.maze_win.box()
        if flags == 0:
            self.maze_win.clear()
            self.show_pattern()
        if flags == 1:
            self.show_message_help()
        self.maze_win.refresh()

    def show_output(self, file):
        h, w = self.outout_maze_win.getmaxyx()
        self.outout_maze_win.addstr(0, w // 3, " OUTPUT-MAZE ")
        with open(file, "r") as f:
            i = 2
            for x in f.readlines():
                line = x[0:len(x) - 1]
                self.outout_maze_win.addstr(i, 3, f"{line}", w - 30)
                i += 1

    def screen_output_maze(self):
        self.outout_maze_win.box()
        self.show_output("output_maze.txt")

    def show_status(self):
        h, w = self.status_win.getmaxyx()
        self.status_win.addstr(0, w // 2, "  STATUS  ")
        x_algo = w // 5
        self.status_win.addstr(h // 2, x_algo,
                               (f" Solving:      {self.status["Solving"]}"))

        self.status_win.addstr(h // 2, x_algo * 3,
                               f"Algo:        {self.status["Algo"]}")

    def show_control(self):
        h, w = self.control_win.getmaxyx()
        self.control_win.addstr(0, w // 2, " CONTROLS ")
        w_chunks = w // 4
        self.control_win.addstr(h // 4, w_chunks, "Algorithm:")
        self.control_win.addstr(h // 4 + 2, w_chunks, "[1] DFS")
        self.control_win.addstr(h // 4 + 4, w_chunks, "[2] Prim's")

        self.control_win.addstr(h // 4, w_chunks * 2, "Actions:")
        self.control_win.addstr(h // 4 + 2, w_chunks * 2, "[G] Generate")
        self.control_win.addstr(h // 4 + 4, w_chunks * 2, "[S] Solve")
        self.control_win.addstr(h // 4 + 6, w_chunks * 2, "[R] Reset")
        self.control_win.addstr(h // 4 + 8, w_chunks * 2, "[Q] Quit")

        self.control_win.addstr(h // 4, w_chunks * 3, "Solving:")
        self.control_win.addstr(h // 4 + 2, w_chunks * 3, "[Y] Yes")
        self.control_win.addstr(h // 4 + 4, w_chunks * 3, "[N] NO")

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
        }
        if key in status:
            status[key]()
            if key not in (ord('q'), ord('Q')):
                self.screen_maze(1)


def main(stdscr):
    curses.curs_set(0)
    curses.cbreak()
    curses.noecho()
    curses.start_color()
    curses.use_default_colors()
    stdscr.keypad(True)

    curses.init_pair(1, curses.COLOR_GREEN, -1)

    display = Display([], stdscr)
    display.create_screen()
    # time.sleep(1)
    display.screen_output_maze()
    display.screen_status()
    display.screen_control()
    display.screen_maze(0)
    curses.napms(2000)
    display.screen_maze(1)
    curses.doupdate()

    while True:
        display.controle(stdscr.getch())


curses.wrapper(main)

import curses
import sys


class Display:
    def __init__(self, maze, stdscr):
        self.maze = maze
        self.stdscr = stdscr
        self.maze_win = None
        self.outout_maze_win = None
        self.status_win = None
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
        h_maze, w_maze = self.maze_win.getmaxyx()
        top_x = (h_maze - 5) // 3
        top_y = (w_maze - 48) // 2
        for i, x in enumerate(self.pattern):
            for j, y in enumerate(x):
                if y == 0:
                    self.maze_win.addstr(i + top_x, j + top_y, "  ")
                else:
                    self.maze_win.addstr(i + top_x, j + top_y, "██",
                                         curses.color_pair(1))
        self.maze_win.addstr(i + top_x * 2, (w_maze - 15) // 2,
                             "[1] NEXT     [2] CLOSE")
        # self.stdscr.refresh()

    def screen_maze(self, flags):
        self.maze_win.box()
        if flags == 0:
            self.show_pattern()

    def screen_output_maze(self):
        self.outout_maze_win.box()

    def screen_status(self):
        self.status_win.box()

    def screen_control(self):
        self.control_win.box()

    def controle(self, key):
        if key == ord('1'):
            self.maze_win.clear()
            self.screen_maze(1)
            self.maze_win.refresh()
        elif key == ord('2'):
            sys.exit()


def main(stdscr):
    curses.curs_set(0)
    curses.cbreak()
    curses.noecho()
    curses.start_color()
    curses.use_default_colors()

    curses.init_pair(1, curses.COLOR_GREEN, -1)

    display = Display([], stdscr)
    display.create_screen()
    display.screen_maze(0)
    display.screen_output_maze()
    display.screen_status()
    display.screen_control()
    stdscr.refresh()
    while True:
        display.controle(stdscr.getch())


curses.wrapper(main)

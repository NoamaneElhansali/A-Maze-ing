import sys
import curses
from maze.Flags import Flags


class InputController:
    def __init__(self, screen):
        self.screen = screen

    def show_control(self):
        h, w = self.screen.control_win.getmaxyx()
        self.screen.control_win.addstr(0, w // 2 - 5, " CONTROLS ")
        w_chunks = w // 6
        self.screen.control_win.addstr(h // 4, w_chunks, "Algorithm:",
                                       curses.A_BOLD)
        self.screen.control_win.addstr(h // 4 + 2, w_chunks, "[1] DFS")
        self.screen.control_win.addstr(h // 4 + 3, w_chunks, "[2] Prim's")

        self.screen.control_win.addstr(h // 4, w_chunks * 2, "Actions:",
                                       curses.A_BOLD)
        self.screen.control_win.addstr(h // 4 + 2, w_chunks * 2,
                                       "[G] Generate")
        self.screen.control_win.addstr(h // 4 + 3, w_chunks * 2, "[S] Solve")
        self.screen.control_win.addstr(h // 4 + 4, w_chunks * 2,
                                       "[R] Reset Grid")
        self.screen.control_win.addstr(h // 4 + 5, w_chunks * 2, "[Q] Quit")
        self.screen.control_win.addstr(h // 4 + 5, w_chunks * 2, "[↵] Show")

        self.screen.control_win.addstr(h // 4, w_chunks * 3, "Solving:",
                                       curses.A_BOLD)
        self.screen.control_win.addstr(h // 4 + 2, w_chunks * 3, "[Y] Yes")
        self.screen.control_win.addstr(h // 4 + 3, w_chunks * 3, "[N] NO")
        self.screen.control_win.addstr(h // 4 + 4, w_chunks * 3,
                                       "[D] Reset Solve")

        self.screen.control_win.addstr(h // 4, w_chunks * 4, "Perfect:",
                                       curses.A_BOLD)
        self.screen.control_win.addstr(h // 4 + 2, w_chunks * 4, "[O] Yes")
        self.screen.control_win.addstr(h // 4 + 3, w_chunks * 4, "[X] NO")
        self.screen.control_win.addstr(h // 4, w_chunks * 5,
                                       "[C] Change color",
                                       curses.A_BOLD)

    def screen_control(self):
        self.screen.control_win.box()
        self.show_control()

    def controle(self, key):
        status = {
            ord('1'): lambda: self.screen.statusPanel.status.update({'Algo':
                                                                     'DFS'}),
            ord('2'): lambda: self.screen.statusPanel.status.update({'Algo':
                                                                     'PRIM'}),
            ord('q'): lambda: sys.exit("[Finished] successfully"),
            ord('Q'): lambda: sys.exit("[Finished] successfully"),
            ord('c'): lambda: self.screen.mazeRenderer.next_color(),
            ord('C'): lambda: self.screen.mazeRenderer.next_color(),
            ord('g'): lambda: (self.screen.statusPanel.status.update(
                {'Action': 'GENERATE'}),
                self.screen.generationMaze.screen_maze(Flags.GENERATE_MAZE)),
            ord('G'): lambda: (self.screen.statusPanel.status.update(
                {'Action': 'GENERATE'}),
                self.screen.generationMaze.screen_maze(Flags.GENERATE_MAZE)),
            ord('s'): lambda: (
                self.screen.generationMaze.screen_maze(Flags.DRAW_SOLVE),
                self.screen.statusPanel.status.update(
                    {'Action': 'SOLVING'})),
            ord('S'): lambda: (
                self.screen.generationMaze.screen_maze(Flags.DRAW_SOLVE),
                self.screen.statusPanel.status.update(
                    {'Action': 'SOLVING'})),
            ord('r'): lambda: (
                self.screen.generate_new_grid(),
                self.screen.generationMaze.screen_maze(Flags.RESET_MAZE),
                self.screen.statusPanel.status.update(
                                   {'Action': 'RESET'})),
            ord('R'): lambda: (
                self.screen.generate_new_grid(),
                self.screen.generationMaze.screen_maze(Flags.RESET_MAZE),
                self.screen.statusPanel.status.update(
                                   {'Action': 'RESET'})),
            ord('d'): lambda: self.screen.mazeRenderer.reset_solve(),
            ord('D'): lambda: self.screen.mazeRenderer.reset_solve(),
            ord('y'): lambda: self.screen.statusPanel.status.update(
                {'Solving': True}),
            ord('Y'): lambda: self.screen.statusPanel.status.update(
                {'Solving': True}),
            ord('n'): lambda: self.screen.statusPanel.status.update(
                {'Solving': False}),
            ord('N'): lambda: self.screen.statusPanel.status.update(
                {'Solving': False}),
            ord('o'): lambda: (self.screen.statusPanel.status.update(
                {'Perfect': True}),
                               setattr(self.screen.data, 'PERFECT', True)),
            ord('O'): lambda: (self.screen.statusPanel.status.update(
                {'Perfect': True}),
                               setattr(self.screen.data, 'PERFECT', True)),
            ord('x'): lambda: (self.screen.statusPanel.status.update(
                {'Perfect': False}),
                               setattr(self.screen.data, 'PERFECT', False)),
            ord('X'): lambda: (self.screen.statusPanel.status.update(
                {'Perfect': False}),
                               setattr(self.screen.data, 'PERFECT', False)),
            ord('\n'): lambda:
            self.screen.generationMaze.screen_maze(Flags.RESET_MAZE)
        }
        if key in status:
            status[key]()
            self.screen.statusPanel.show_status()
            self.screen.status_win.refresh()

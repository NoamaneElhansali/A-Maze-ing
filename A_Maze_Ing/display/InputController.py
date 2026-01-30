import sys
import curses
from A_Maze_Ing.maze.Flags import Flags
from typing import Any, Callable


class InputController:

    def __init__(self, screen: Any) -> None:
        self.screen = screen

    def show_control(self) -> None:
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

    def screen_control(self) -> None:
        self.screen.control_win.box()
        self.show_control()

    def set_algo(self, algo: str) -> None:
        self.screen.statusPanel.status['Algo'] = algo

    def quit_app(self) -> None:
        sys.exit("[Finished] successfully")

    def generate_maze(self) -> None:
        self.screen.statusPanel.status['Action'] = 'GENERATE'
        self.screen.generationMaze.screen_maze(Flags.GENERATE_MAZE)

    def solve_maze(self) -> None:
        self.screen.statusPanel.status['Action'] = 'SOLVING'
        self.screen.generationMaze.screen_maze(Flags.DRAW_SOLVE)

    def reset_maze(self) -> None:
        self.screen.statusPanel.status['Action'] = 'RESET'
        self.screen.generate_new_grid()
        self.screen.generationMaze.screen_maze(Flags.RESET_MAZE)

    def set_solving(self, value: bool) -> None:
        self.screen.statusPanel.status['Solving'] = value

    def set_perfect(self, value: bool) -> None:
        self.screen.statusPanel.status['Perfect'] = value
        self.screen.data.PERFECT = value

    def controle(self, key: int) -> None:
        actions: dict[int, Callable[[], None]] = {
            ord('1'): lambda: self.set_algo('DFS'),
            ord('2'): lambda: self.set_algo('PRIM'),

            ord('q'): self.quit_app,
            ord('Q'): self.quit_app,

            ord('c'): self.screen.mazeRenderer.next_color,
            ord('C'): self.screen.mazeRenderer.next_color,

            ord('g'): self.generate_maze,
            ord('G'): self.generate_maze,

            ord('s'): self.solve_maze,
            ord('S'): self.solve_maze,

            ord('r'): self.reset_maze,
            ord('R'): self.reset_maze,

            ord('d'): self.screen.mazeRenderer.reset_solve,
            ord('D'): self.screen.mazeRenderer.reset_solve,

            ord('y'): lambda: self.set_solving(True),
            ord('Y'): lambda: self.set_solving(True),

            ord('n'): lambda: self.set_solving(False),
            ord('N'): lambda: self.set_solving(False),

            ord('o'): lambda: self.set_perfect(True),
            ord('O'): lambda: self.set_perfect(True),

            ord('x'): lambda: self.set_perfect(False),
            ord('X'): lambda: self.set_perfect(False),

            ord('\n'): lambda:
                self.screen.generationMaze.screen_maze(Flags.RESET_MAZE),
        }

        action = actions.get(key)
        if action:
            action()
            self.screen.statusPanel.show_status()
            self.screen.status_win.refresh()

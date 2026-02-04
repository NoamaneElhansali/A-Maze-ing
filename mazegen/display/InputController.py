import sys
import curses
from mazegen.maze import Flags
from typing import Any, Callable


class InputController:
    """
    Handles user input for controlling the maze application.

    This class maps key presses to specific actions, such as
    generating the maze, solving it, resetting the grid, or changing settings.
    It interacts directly with the screen's windows and status panel.

    Attributes:
        screen (Any): The Display object containing maze windows, renderers,
          and status panel.
    """
    def __init__(self, screen: Any) -> None:
        """
        Initialize the InputController with a screen/display object.

        Args:
            screen (Any): Display object that holds windows, grid, and
              configuration.
        """
        self.screen = screen

    def show_control(self) -> None:
        """
        Display the controls menu on the control window.

        The menu shows key mappings for:
        - Selecting algorithm (DFS, Prim)
        - Maze actions (Generate, Solve, Reset, Quit)
        - Solving options
        - Perfect maze toggle
        - Color change
        """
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
        """
        Draw the control window border and show control instructions.
        """
        self.screen.control_win.box()
        self.show_control()

    def set_algo(self, algo: str) -> None:
        """
        Set the maze generation algorithm in the status panel.

        Args:
            algo (str): Algorithm name ('DFS' or 'PRIM').
        """
        self.screen.statusPanel.status['Algo'] = algo

    def quit_app(self) -> None:
        """Exit the application immediately."""
        sys.exit(0)

    def generate_maze(self) -> None:
        """Trigger maze generation using the GenerationMaze renderer."""
        self.screen.statusPanel.status['Action'] = 'GENERATE'
        self.screen.generationMaze.screen_maze(Flags.GENERATE_MAZE)

    def solve_maze(self) -> None:
        """Trigger maze solving using the GenerationMaze renderer."""
        self.screen.statusPanel.status['Action'] = 'SOLVING'
        self.screen.generationMaze.screen_maze(Flags.DRAW_SOLVE)

    def reset_maze(self) -> None:
        """Reset the maze grid and redraw it."""
        self.screen.statusPanel.status['Action'] = 'RESET'
        self.screen.generate_new_grid()
        self.screen.generationMaze.screen_maze(Flags.RESET_MAZE)

    def set_solving(self, value: bool) -> None:
        """
        Set whether the maze is currently being solved.

        Args:
            value (bool): True if solving, False otherwise.
        """
        self.screen.statusPanel.status['Solving'] = value

    def set_perfect(self, value: bool) -> None:
        """
        Set whether the maze should be perfect (no loops).

        Args:
            value (bool): True for perfect maze, False otherwise.
        """
        self.screen.statusPanel.status['Perfect'] = value
        self.screen.data.PERFECT = value

    def controle(self, key: int) -> None:
        """
        Map a pressed key to its corresponding action and execute it.

        Args:
            key (int): ASCII code of the pressed key.

        Actions handled:
            - Algorithm selection: '1' -> DFS, '2' -> Prim
            - Maze generation and solving: 'G', 'S'
            - Resetting maze or solve: 'R', 'D'
            - Toggle solving and perfect flags: 'Y', 'N', 'O', 'X'
            - Change color: 'C'
            - Quit: 'Q'
            - Reset grid: Enter key ('\n')
        """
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

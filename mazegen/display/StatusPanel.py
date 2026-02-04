import curses
from typing import Any


class StatusPanel:
    """
    Handles the display of the maze's current status in a dedicated panel.

    This class updates and shows key information such as the current algorithm,
    whether the maze is being solved, if the maze is perfect, and the current
      action.

    Attributes:
        screen (Any): The Display object containing the status window and maze
          configuration.
        status (dict): Dictionary storing the current status of the maze with
          keys:
            - 'Algo': The algorithm being used (e.g., 'DFS' or 'PRIM').
            - 'Solving': Boolean indicating if the maze is currently being
              solved.
            - 'Action': Current action being performed (e.g., 'GENERATE',
              'RESET').
            - 'Perfect': Boolean indicating if the maze is perfect.
    """
    def __init__(self, screen: Any) -> None:
        """
        Initialize the StatusPanel with a display/screen object.

        Args:
            screen (Any): Display object managing maze windows and
              configuration.
        """
        self.screen = screen
        self.status = {
            'Algo': getattr(self.screen.data, 'ALGO', None),
            'Solving': False,
            'Action': None,
            'Perfect': getattr(self.screen.data, 'PERFECT', True)
        }

    def show_status(self) -> None:
        """
        Render the current status information in the status window.

        Displays the algorithm, solving state, maze perfection, and current
          action
        with a boxed layout in the status window.
        """
        self.screen.status_win.clear()
        self.screen.status_win.box()
        h, w = self.screen.status_win.getmaxyx()
        self.screen.status_win.addstr(0, w // 2 - 4, " STATUS ", curses.A_BOLD)
        x_algo = w // 4
        self.screen.status_win.addstr(2, x_algo,
                                      f"Algo   :       {self.status['Algo']}",
                                      curses.A_BOLD)

        self.screen.status_win.addstr(
            4,
            x_algo,
            (f"Solving:       {self.status['Solving']}"), curses.A_BOLD)

        self.screen.status_win.addstr(
            6, x_algo,
            f"Perfect:       {self.status['Perfect']}", curses.A_BOLD)

        self.screen.status_win.addstr(
            8,
            x_algo,
            f"Action :       {self.status['Action']}", curses.A_BOLD)

    def screen_status(self) -> None:
        """
        Draw the status window border and display the current status.

        This method ensures the status window is boxed before updating its
          contents.
        """
        self.screen.status_win.box()
        _, w = self.screen.status_win.getmaxyx()
        self.show_status()

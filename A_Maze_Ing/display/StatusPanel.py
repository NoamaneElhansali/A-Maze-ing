import curses
from typing import Any


class StatusPanel:
    def __init__(self, screen: Any) -> None:
        self.screen = screen
        self.status = {
            'Algo': getattr(self.screen.data, 'ALGO', None),
            'Solving': False,
            'Action': None,
            'Perfect': getattr(self.screen.data, 'PERFECT', True)
        }

    def show_status(self) -> None:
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
        self.screen.status_win.box()
        _, w = self.screen.status_win.getmaxyx()
        self.show_status()

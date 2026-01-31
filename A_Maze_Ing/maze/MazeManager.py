from A_Maze_Ing.core.matrix import Matrix
from A_Maze_Ing.input_output.configParse import ConfigParse
import curses
import sys
from pydantic import ValidationError
from A_Maze_Ing.display.render_maze import Display
from .Flags import Flags
from typing import Any


class MazeManager:
    def __init__(self) -> None:
        self.data: Any = []

    def check_args(self) -> None:
        if len(sys.argv) != 2:
            sys.exit("Error : wrong number of args")

    def parse(self) -> None:
        try:
            config = ConfigParse(sys.argv[1])
            self.data = config.get_data()
        except (ValidationError, ValueError) as e:
            sys.exit(f"Failed to read maze config: {e}")

    def generate(self, display: Display, flags: Flags) -> None:
        display.create_screen()
        display.screen_output_maze()
        display.statusPanel.screen_status()
        display.inputController.screen_control()
        if flags == Flags.ON_DISPLAY_MAZE:
            display.generationMaze.screen_maze(Flags.SHOW_PATTERN)
            curses.napms(1500)
        display.generationMaze.screen_maze(Flags.CLEAR)

    def start_display(self) -> None:
        def main(stdscr: Any) -> None:
            curses.curs_set(0)
            curses.cbreak()
            curses.noecho()
            curses.start_color()
            curses.use_default_colors()
            stdscr.keypad(True)
            curses.init_pair(1, curses.COLOR_GREEN, -1)
            curses.init_pair(2, curses.COLOR_BLUE, -1)
            curses.init_pair(3, curses.COLOR_YELLOW, -1)
            curses.init_pair(4, curses.COLOR_RED, -1)
            curses.init_pair(5, curses.COLOR_WHITE, curses.COLOR_BLACK)
            curses.init_pair(6, curses.COLOR_CYAN, -1)
            curses.init_pair(7, curses.COLOR_MAGENTA, -1)
            curses.init_pair(9, curses.COLOR_WHITE, -1)
            matrix = Matrix(self.data.WIDTH, self.data.HEIGHT, self.data)

            try:
                display = Display(matrix, self.data, stdscr)
                self.generate(display, Flags.ON_DISPLAY_MAZE)

                curses.doupdate()

                while True:
                    key = stdscr.getch()
                    display.inputController.controle(key)
                    if key == curses.KEY_RESIZE:
                        stdscr.clear()
                        self.generate(display, Flags.OFF_DISPLAY_MAZE)
                        stdscr.refresh()
            except Exception as e:
                sys.exit(f"Error Ecran : {e}")
            except KeyboardInterrupt:
                sys.exit("you pressed CTRL + C")
        curses.wrapper(main)

from core.matrix import Matrix
from input_output.configParse import ConfigParse
import curses
import sys
from pydantic import ValidationError
from display.render_maze import Display


def start_display():
    def main(stdscr):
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
        matrix = Matrix(data.WIDTH, data.HEIGHT)

        try:
            display = Display(matrix, data, stdscr)
            display.create_screen()
            display.screen_output_maze()
            display.statusPanel.screen_status()
            display.inputController.screen_control()
            display.generationMaze.screen_maze(0)
            curses.napms(1500)
            display.generationMaze.screen_maze(1)
            curses.doupdate()

            while True:
                display.inputController.controle(stdscr.getch())
        except Exception as e:
            sys.exit(f"Error Ecran : {e}")
    curses.wrapper(main)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Error : wrong number of args")
    try:
        config = ConfigParse(sys.argv[1])
        data = config.get_data()
    except (ValidationError, ValueError) as e:
        sys.exit(f"Failed to read maze config: {e}")

    start_display()

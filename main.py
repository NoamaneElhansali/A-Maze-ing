from maze import Maze
from matrix import Matrix
from output_file import maze_info
from configParse import ConfigParse
from ErrorHandler import ParseError
from enums import Wall
import curses
import sys


#still working on it 


def run_curses(grid, path):
    def main(stdscr):
        stdscr.clear()
        curses.start_color()
        curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)

        i = 0
        k = 0
        for row in grid:
            j = 0
            for cell in row:
                if cell.has_wall(Wall.TOP):
                    stdscr.addstr(i, j, "█████")    
                else:
                    stdscr.addstr(i, j, "█   █")

                if cell.has_wall(Wall.LEFT):
                    stdscr.addstr(i + 1, j, "█")         
                else:
                    stdscr.addstr(i + 1, j, " ")
                
                if cell.location in path:
                    stdscr.addstr(i + 1, j + 1, "███", curses.color_pair(1))

                if cell.has_wall(Wall.RIGHT):
                    stdscr.addstr(i + 1, j + 4, "█")
                else:
                    stdscr.addstr(i + 1, j + 4, " ")

                if cell.has_wall(Wall.BOTTOM):
                    stdscr.addstr(i + 2, j, "█████")
                else:
                    stdscr.addstr(i + 2, j, "█   █")                  

                j += 4                    
            i += 2
        i = 0

        stdscr.refresh()
        stdscr.getch()
    curses.wrapper(main)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Error : wrong number of args")
    try:
        config = ConfigParse(sys.argv[1])
        data = config.get_config()
    except ParseError as e:
        sys.exit(f"Failed to read maze config: {e}")

    matrix = Matrix(data["WIDTH"], data["HEIGHT"])
    matrix.generate_grid()
    grid = matrix.get_matrix()
    maze = Maze(grid, data)
    maze.create_maze("DFS")
    path = maze.solve_maze()
    hex = maze_info(grid)
    h = hex.to_hex()
    hex.print_to_file(h, data["ENTRY"], data["EXIT"], path)
    run_curses(grid, path)


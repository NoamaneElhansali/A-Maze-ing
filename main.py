from core.matrix import Matrix
from input_output.configParse import ConfigParse
import curses
import sys
from pydantic import ValidationError
from display.render_maze import Display


#still working on it 
# def print_maze(grid, width, height):
#     # Characters l-rasm
#     WALL = "█"
#     PATH = "  "
#     RED_DOT = "\033[31m█\033[0m " # L-pattern 42 ghadi iban b l-hmer
    
#     # 1. Affichi l-sif (roof) dial l-maze kamel
#     print(WALL * (width * 2 + 1))

#     for y in range(height):
#         # 2. Line dial l-khwaya (Paths + Vertical Walls)
#         row_str = WALL
#         for x in range(width):
#             cell = grid[x][y]
#             # Ila kant paint=True (dial pattern 42), dirha b l-hmer
#             content = RED_DOT if getattr(cell, 'paint', False) else PATH
#             row_str += content
            
#             # Wall li 3la l-imn (Right)
#             if cell.has_wall(Wall.RIGHT):
#                 row_str += WALL
#             else:
#                 row_str += " "
#         print(row_str)

#         # 3. Line dial l-hitane l-tehtaniyin (Bottom Walls)
#         bottom_str = WALL
#         for x in range(width):
#             cell = grid[x][y]
#             # Wall li l-teht (Bottom)
#             if cell.has_wall(Wall.BOTTOM):
#                 bottom_str += WALL * 2
#             else:
#                 bottom_str += PATH
#             bottom_str += WALL
#         print(bottom_str)


# def run_curses(grid, path=None):
#     def main(stdscr):
#         stdscr.clear()
#         curses.start_color()
#         curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)

#         i = 0
#         k = 0
#         for row in grid:
#             j = 0
#             for cell in row:
#                 if cell.has_wall(Wall.TOP):
#                     stdscr.addstr(i, j, "█████")    
#                 else:
#                     stdscr.addstr(i, j, "█   █")

#                 if cell.has_wall(Wall.LEFT):
#                     stdscr.addstr(i + 1, j, "█")         
#                 else:
#                     stdscr.addstr(i + 1, j, " ")

#                 if cell.paint:
#                     stdscr.addstr(i + 1, j + 1, "███",
#                                   curses.color_pair(1) | curses.A_DIM)
#                 # if cell.location in path:
#                 #     stdscr.addstr(i + 1, j + 1, "███", curses.color_pair(1))

#                 if cell.has_wall(Wall.RIGHT):
#                     stdscr.addstr(i + 1, j + 4, "█")
#                 else:
#                     stdscr.addstr(i + 1, j + 4, " ")

#                 if cell.has_wall(Wall.BOTTOM):
#                     stdscr.addstr(i + 2, j, "█████")
#                 else:
#                     stdscr.addstr(i + 2, j, "█   █")                  

#                 j += 4                    
#             i += 2
#         i = 0

#         stdscr.refresh()
#         stdscr.getch()
#     curses.wrapper(main)

# def main(stdscr):
#     curses.curs_set(0)
#     curses.cbreak()
#     curses.noecho()
#     curses.start_color()
#     curses.use_default_colors()
#     stdscr.keypad(True)

#     curses.init_pair(1, curses.COLOR_GREEN, -1)

#     display = Display([], stdscr)
#     display.create_screen()
#     # time.sleep(1)
#     display.screen_output_maze()
#     display.screen_status()
#     display.screen_control()
#     display.screen_maze(0)
#     curses.napms(2000)
#     display.screen_maze(1)
#     curses.doupdate()

#     while True:
#         display.controle(stdscr.getch())


# curses.wrapper(main)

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
        matrix = Matrix(data.WIDTH, data.HEIGHT)
        # grid = matrix.generate_grid()
        # maze = Maze(grid, data)
        # maze.create_maze(data.ALGO)
        try:
            display = Display(matrix, data, stdscr)
            display.create_screen()
            # time.sleep(1)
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
    # path = maze.solve_maze()
    # hex = maze_info(grid)
    # h = hex.to_hex()
    # hex.print_to_file(h, data["ENTRY"], data["EXIT"], path)
    # run_curses(grid)
    start_display()

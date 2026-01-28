from maze.maze import Maze
from core.matrix import Matrix
from input_output.output_file import maze_info
from input_output.configParse import ConfigParse
from core.enums import Wall
import curses
import sys
from pydantic import ValidationError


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


def run_curses(grid, path=None):
    def main(stdscr):
        stdscr.clear()
        curses.start_color()
        curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)

        i = 0
        for pp, row in enumerate(grid):
            j = 0
            for p, cell in enumerate(row):
                if cell.has_wall(Wall.TOP):
                    stdscr.addstr(i, j, "█████")    
                else:
                    draw_left = (
                        p == 0
                        or cell.has_wall(Wall.LEFT)
                        or (pp > 0 and grid[pp - 1][p].has_wall(Wall.LEFT))
                        )

                    stdscr.addstr(i, j, "█" if draw_left else " ")
                    stdscr.addstr(i, j + 1, "   ")
                    draw_right = (
                        p == len(row) - 1
                        or cell.has_wall(Wall.RIGHT)
                        or (pp > 0 and grid[pp - 1][p].has_wall(Wall.RIGHT))
                            )
                    stdscr.addstr(i, j + 4, "█" if draw_right else " ")
                    


                    

                if cell.has_wall(Wall.LEFT):
                    stdscr.addstr(i + 1, j, "█")         
                else:
                    stdscr.addstr(i + 1, j, " ")

                if cell.paint:
                    stdscr.addstr(
                        i + 1, j + 1, "███",
                        curses.color_pair(1) | curses.A_DIM
                        )
                # if cell.location in path:
                #     stdscr.addstr(i + 1, j + 1, "███", curses.color_pair(1))

                if cell.has_wall(Wall.RIGHT):
                    stdscr.addstr(i + 1, j + 4, "█")
                else:
                    stdscr.addstr(i + 1, j + 4, " ")

                if cell.has_wall(Wall.BOTTOM):
                    stdscr.addstr(i + 2, j, "█████")
                else:
                    draw_left = (
                        p == 0
                        or cell.has_wall(Wall.LEFT)
                        or (pp < len(grid) - 1 and grid[pp + 1][p].has_wall(Wall.LEFT))
                        )

                    stdscr.addstr(i + 2, j, "█" if draw_left else " ")
                    stdscr.addstr(i + 2, j + 1, "   ")
                    draw_right = (
                        p == len(row) - 1
                        or cell.has_wall(Wall.RIGHT)
                        or (pp < len(grid) - 1 and grid[pp + 1][p].has_wall(Wall.RIGHT))
                            )
                    stdscr.addstr(i + 2, j + 4, "█" if draw_right else " ")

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
        data = config.get_data()
    except (ValidationError, ValueError) as e:
        sys.exit(f"Failed to read maze config: {e}")
    matrix = Matrix(data.WIDTH, data.HEIGHT)
    grid = matrix.generate_grid()
    maze = Maze(grid, data)
    maze.create_maze(data.ALGO)
    path = maze.solve_maze()
    hex = maze_info(grid, data.OUTPUT_FILE)
    h = hex.to_hex()
    hex.print_to_file(h, data.ENTRY, data.EXIT, path)
    run_curses(grid)

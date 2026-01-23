from maze import Maze
from matrix import Matrix
from configParse import ConfigParse
from ErrorHandler import ParseError
import sys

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


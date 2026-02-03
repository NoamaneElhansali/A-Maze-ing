from A_Maze_Ing.maze.MazeManager import MazeManager


if __name__ == "__main__":
    mazeManager = MazeManager()
    mazeManager.check_args()
    mazeManager.parse()
    mazeManager.start_display()

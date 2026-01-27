# import curses

<<<<<<< HEAD

def main(stdscr):
    curses.curs_set(0)
    curses.noecho()
    curses.cbreak()
    stdscr.keypad(True)

    h, w = stdscr.getmaxyx()
    width_maze = (w // 3) * 2
    maze_win = stdscr.subwin(
        h // 3 * 2, width_maze, 0, 0
    )

    info_win = stdscr.subwin(h, w // 3, 0, width_maze)
    maze_win.box()
    info_win.box()
    pattern = [
        [1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1,
         0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1,
         1, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0,
         0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0,
         0, 0],
        [1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0,
         0, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0,
         1, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0,
         0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0,
         0, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1,
         0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1,
         1, 1],
        ]
    maze_win.addstr(0, width_maze // 2, f" {h} {w}")

    h_maze, w_maze = maze_win.getmaxyx()
    top_x = (h_maze - 5) // 2
    top_y = (w_maze - 48) // 3
    
    
    for i, x in enumerate(pattern):
        for j, y in enumerate(x):
            if y == 0:
                maze_win.addstr(i + top_x, j + top_y, "  ")
            else:
                maze_win.addstr(i + top_x, j + top_y, "██")
    # maze_win.addstr(2, 2, f"{h_maze} {w_maze} | {top_x}  {top_y}")
    # stdscr.refresh()
    while True:
        key = stdscr.getch()
        if key == ord('1'):
            maze_win.clear()
            maze_win.box()
            maze_win.refresh()
    


# curses.wrapper(main)

# class DisplayMaze:
#     def __init__(self):
#         pass
    
#     def 

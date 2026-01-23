from enum import IntFlag


class Wall(IntFlag):
    LEFT   = 1
    BOTTOM = 2
    RIGHT  = 4
    TOP    = 8 
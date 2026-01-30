from A_Maze_Ing.core.enums import Wall


class Cell:
    def __init__(self, x: int, y: int) -> None:
        self.location = (x, y)
        self.visited = False
        self._walls = 15
        self.paint = False
        self.in_pattern = False

    def remove_wall(self, wall: Wall) -> None:
        if wall in Wall:
            self._walls &= ~wall

    def add_wall(self, wall: Wall) -> None:
        if wall in Wall:
            self._walls |= wall

    def has_wall(self, wall: Wall) -> bool:
        return bool((self._walls & wall) != 0)

    def get_walls(self) -> int:
        """Return the wall bitmask (0-15)."""
        return self._walls

    def seen(self, v: bool) -> None:
        """Mark cell as visited/unvisited."""
        self.visited = v

    def color(self) -> bool:
        """Return paint status for rendering."""
        return self.paint

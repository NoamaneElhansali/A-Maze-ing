from enums import Wall


class Cell:
    """Represents a single cell in the maze grid."""
    
    def __init__(self, x: int, y: int) -> None:
        self.location = (x, y)
        self.visited = False
        self._walls = 15  # 1111 in binary = all 4 walls present
        self.paint = False
        
    def remove_wall(self, wall: Wall) -> None:
        """Remove a wall using bitwise AND with complement."""
        if wall in Wall:
            self._walls &= ~wall

    def add_wall(self, wall: Wall) -> None:
        """Add a wall using bitwise OR."""
        if wall in Wall:
            self._walls |= wall

    def has_wall(self, wall: Wall) -> bool:
        """Check if a specific wall exists."""
        return (self._walls & wall) != 0
    
    def get_walls(self):
        """Return the wall bitmask (0-15)."""
        return self._walls
    
    def seen(self, v):
        """Mark cell as visited/unvisited."""
        self.visited = v

    def color(self) -> bool:
        """Return paint status for rendering."""
        return self.paint
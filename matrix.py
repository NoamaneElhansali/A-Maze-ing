from Cell import Cell


class Matrix:
    """Manages the 2D grid of Cell objects for the maze."""
    
    def __init__(self, rows, cols):
        self._matrix = []
        self.rows = rows
        self.cols = cols

    def add_cell(self, cell, x):
        """Append a cell to row x."""
        self._matrix[x].append(cell)

    def create_cell(self, x, y):
        """Factory method to create a new Cell at position (x, y)."""
        return Cell(x, y)

    def generate_rows(self, rows):
        """Initialize empty rows in the matrix."""
        for _ in range(rows):
            row = []
            self._matrix.append(row)
            
    def generate_grid(self):
        """Build the full grid with all cells having closed walls (1111)."""
        self.generate_rows(self.rows)
        for i in range(self.rows):
            for j in range(self.cols):
                cell = self.create_cell(i, j)
                self.add_cell(cell, i)
                
    def get_matrix(self):
        """Return the 2D cell matrix."""
        return self._matrix

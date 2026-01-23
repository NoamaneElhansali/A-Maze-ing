from Cell import Cell


class Matrix:
    def __init__(self, rows, cols):
        self._matrix = []
        self.rows = rows
        self.cols = cols

    def add_cell(self, cell, x ):
        self._matrix[x].append(cell)

    def create_cell(self, x, y):
        return  Cell(x, y)

    def generate_rows(self, rows):
        for _ in range(rows):
            row = []
            self._matrix.append(row)

    def generate_grid(self):
        self.generate_rows(self.rows)
        for i in range(self.rows):
            for j in range(self.cols):
                cell = self.create_cell(i, j)
                self.add_cell(cell, i)
    
    def get_matrix(self):
        return self._matrix

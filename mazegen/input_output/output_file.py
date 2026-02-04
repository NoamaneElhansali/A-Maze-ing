import os
from typing import Any


class maze_info:
    def __init__(self, grid: list[list[Any]], file_name: str) -> None:
        self.grid = grid
        self.file_name = file_name

    def convert(self, num: int) -> str:
        hex = ""
        if num == 0:
            hex += "0"
            return hex
        base = "0123456789ABCDEF"
        while num > 15:
            hex += base[num % 16]
            num //= 16
        hex += base[num % 16]
        hex = hex[::-1]
        return hex

    def print_to_file(self, hex: str, entry: tuple[int, int],
                      exit: tuple[int, int],
                      path: str) -> None:
        if os.path.exists(self.file_name):
            with open(self.file_name, "w"):
                pass

        x, y = entry
        i, j = exit

        with open(self.file_name, "a") as file:
            file.write(hex)
            file.write("\n")
            file.write(str(x) + "," + str(y))
            file.write("\n")
            file.write(str(i) + "," + str(j))
            file.write("\n")
            if path:
                file.write(path)

    def to_hex(self) -> str:
        hex = ""
        for row in self.grid:
            line = ""
            for col in row:
                line += self.convert(col.get_walls())
            line += "\n"
            hex += line
        return hex

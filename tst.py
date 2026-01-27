# import random
# from typing import List, Tuple
# from enums import Wall


# class Dfs:
#     """Depth-First Search maze generator and solver."""
    
#     def __init__(self, maze):
#         self.maze = maze
#         self.cell = self.maze.matrix  # 2D grid of cells

#     def choose_dir(self, neighbor, x, y):
#         """Mark unvisited neighbors as available directions."""
#         if x - 1 >= 0 and not self.cell[x - 1][y].visited:
#             neighbor["top"] = 1
#         if y + 1 < self.maze.cols and not self.cell[x][y + 1].visited:
#             neighbor["right"] = 1
#         if x + 1 < self.maze.rows and not self.cell[x + 1][y].visited:
#             neighbor["bottom"] = 1
#         if y - 1 >= 0 and not self.cell[x][y - 1].visited:
#             neighbor["left"] = 1
    
#     def update_walls(self, diranction, x, y):
#         """Remove walls between current cell and neighbor, then recurse."""
#         if diranction == "right" and not self.cell[x][y + 1].visited:
#             self.cell[x][y].remove_wall(Wall.RIGHT)
#             self.cell[x][y + 1].remove_wall(Wall.LEFT)
#             self.generate(x, y + 1)
#         elif diranction == "top" and not self.cell[x - 1][y].visited:
#             self.cell[x][y].remove_wall(Wall.TOP)
#             self.cell[x - 1][y].remove_wall(Wall.BOTTOM)
#             self.generate(x -1, y)
#         elif diranction == "bottom" and not self.cell[x + 1][y].visited:
#             self.cell[x][y].remove_wall(Wall.BOTTOM)
#             self.cell[x + 1][y].remove_wall(Wall.TOP)
#             self.generate(x + 1, y)
#         elif diranction == "left" and not self.cell[x][y - 1].visited:
#             self.cell[x][y].remove_wall(Wall.LEFT)
#             self.cell[x][y - 1].remove_wall(Wall.RIGHT)
#             self.generate(x, y - 1)

#     def generate(self, x = 0, y = 0):
#         """Recursively generate maze using DFS from position (x, y)."""
#         # Bounds check
#         if x < 0 or x >= self.maze.rows or y < 0 or y >= self.maze.cols:
#             return

#         # Skip already visited cells
#         if self.cell[x][y].visited:
#             return

#         self.cell[x][y].seen(True)

#         # Track available neighbor directions
#         neighbors = {
#             "top": 0,
#             "right": 0,
#             "bottom": 0,
#             "left": 0
#         }

#         if self.maze.perfect:
#             # Perfect maze: only visit unvisited neighbors
#             self.choose_dir(neighbors, x, y)
#         else:
#             # Imperfect maze: 20% chance to allow any valid direction
#             if self.maze.seed.random() < 0.1:
#                 if x - 1 >= 0 and not self.cell[x - 1][y].in_pattern:
#                     neighbors["top"] = 1
#                 if y + 1 < self.maze.cols and not self.cell[x][y + 1].in_pattern:
#                     neighbors["right"] = 1
#                 if x + 1 < self.maze.rows and not self.cell[x + 1][y].in_pattern:
#                     neighbors["bottom"] = 1
#                 if y - 1 >= 0 and not self.cell[x][y - 1].in_pattern:
#                     neighbors["left"] = 1
#             else:
#                 self.choose_dir(neighbors, x , y)

#         # Shuffle directions for randomized maze generation
#         diractions = [k for k,v in neighbors.items() if v == 1]
#         self.maze.seed.shuffle(diractions)

#         # Explore each direction
#         for diranction in diractions:
#             if self.maze.perfect:
#                 self.update_walls(diranction, x, y)
#             else:
#                 if self.maze.seed.random() < 0.05 and not self.cell[x][y].in_pattern:
#                     if diranction == "right":
#                         self.cell[x][y].remove_wall(Wall.RIGHT)
#                         self.cell[x][y + 1].remove_wall(Wall.LEFT)
#                         self.generate(x, y + 1)
#                     elif diranction == "top":
#                         self.cell[x][y].remove_wall(Wall.TOP)
#                         self.cell[x - 1][y].remove_wall(Wall.BOTTOM)
#                         self.generate(x -1, y)
#                     elif diranction == "bottom":
#                         self.cell[x][y].remove_wall(Wall.BOTTOM)
#                         self.cell[x + 1][y].remove_wall(Wall.TOP)
#                         self.generate(x + 1, y)
#                     elif diranction == "left":
#                         self.cell[x][y].remove_wall(Wall.LEFT)
#                         self.cell[x][y - 1].remove_wall(Wall.RIGHT)
#                         self.generate(x, y - 1)
#                 else:
#                     self.update_walls(diranction, x, y)

#     def generate_dfs(self):
#         """Main entry point: generate the maze with DFS algorithm."""
#         self.generate()






# diractions = {
#     "top" : (-1 , 0),
#     "right" : (0,  1),
#     "bottom" : (1, 0),
#     "left" : (0, -1),
# }

# neighbors = {}

# for diraction, (xd, yd) in diractions.items():
#     x, y = x + xd, y + yd
    
#     if x >= 0 and x < rows and y >= 0 and y < cols and  grid[x][y] == 0:
#         neighbors[diraction] = 1
        
# return neighbors







# if self.maze.seed.random() < 0.1:
#                 if x - 1 >= 0 and self.cell[x - 1][y]:
#                     neighbors["top"] = 1
#                 if y + 1 < self.maze.cols and self.cell[x][y + 1]:
#                     neighbors["right"] = 1
#                 if x + 1 < self.maze.rows and self.cell[x + 1][y]:
#                     neighbors["bottom"] = 1
#                 if y - 1 >= 0 and self.cell[x][y - 1]:
#                     neighbors["left"] = 1

# if x - 1 >= 0 and not self.cell[x - 1][y].visited:
#             neighbor["top"] = 1
#         if y + 1 < self.maze.cols and not self.cell[x][y + 1].visited:
#             neighbor["right"] = 1
#         if x + 1 < self.maze.rows and not self.cell[x + 1][y].visited:
#             neighbor["bottom"] = 1
#         if y - 1 >= 0 and not self.cell[x][y - 1].visited:
#             neighbor["left"] = 1



# from ErrorHandler import ParseError


# class ConfigParse():
#     KEYS = [
#         "WIDTH",
#         "HEIGHT",
#         "ENTRY",
#         "EXIT",
#         "PERFECT",
#         "OUTPUT_FILE",
#         "SEED",
#         "ALGO"
#     ]

#     def __init__(self, filename: str):
#         self.filename = filename
#         self.data = {}
#         self._parsed = False

#     def get_key(self, key):
#         isvalid = False
#         for k in self.KEYS:
#             if k == key:
#                 isvalid = True
#         if not isvalid:
#             print(f"Error {key} is not found")
#             return None
#         try:
#             self.parse_config()
#         except ParseError as e:
#             print("Error ", e)
#             return None
#         return self.data.get(key)

#     def get_config(self):
#         try:
#             data = self.parse_config()
#             return data
#         except ParseError as e:
#             print("Error ", e)
#             return None

#     def parse_config(self):
#         if self._parsed:
#             return
#         with open(self.filename, "r") as file:
#             for line in file:
#                 line = line.strip()

#                 if not line or line.startswith("#"):
#                     continue

#                 key, value = self.parse_line(line)
#                 self.convert_value(key, value)
#             self.check_keys()
#             self._parsed = True
#             return self.data

#     def parse_line(self, line):
#         line = line.split("=")

#         if len(line) != 2:
#             raise ParseError("wrong number of keys and values")

#         key, value = line
#         if not key or not value:
#             raise ParseError("key or value is empty")

#         if key not in self.KEYS:
#             raise ParseError(f"unknown key: {key}")

#         return key, value

#     def convert_value(self, key, value):
#         size = ["WIDTH", "HEIGHT", "SEED"]
#         coord = ["ENTRY", "EXIT"]

#         if key in size:
#             try:
#                 num = int(value)
#                 if num > 0:
#                     self.data[key] = num
#                 else:
#                     raise ValueError("")
#             except ValueError:
#                 raise ParseError("wrong value")

#         elif key in coord:
#             try:
#                 coords = tuple(
#                     int(v.strip()) for v in value.split(',')
#                             )
#                 if len(coords) != 2:
#                     raise ParseError("value contains wrong number")
#                 self.data[key] = coords
#             except ValueError:
#                 raise ParseError("wrong value")

#         elif key == "PERFECT":
#             if value not in ["True", "False"]:
#                 raise ParseError("wrong value")
#             self.data[key] = value == "True"

#         elif key == "OUTPUT_FILE":
#             if value == "maze.txt":
#                 self.data[key] = value
#             else:
#                 raise ParseError("wrong value")
#         elif key == "ALGO":
#             if value == "DFS" or value == "PRIM":
#                 self.data[key] = value
#             else:
#                 raise ParseError("wrong value")
#         # elif key == "SEED":
#         #     if value is None:
#         #         self.data[key] = None
#         #     else:
#         #         try:
#         #             num = int(value)
#         #             self.data[key] = num
#         #         except ValueError:
#         #             raise ParseError("wrong value")


#     def check_keys(self):
#         missing = set(self.data.keys()) == set(self.KEYS)
#         if not missing:
#             raise ParseError("missing keys")
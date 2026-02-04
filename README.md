*This project has been created as part of the 42 curriculum by maouinat, nelhansa.*

# A-Maze-Ing

## Description

A-Maze-Ing is a maze generation and solving application built in Python. The project creates mazes using configurable algorithms and solves them to find the shortest path, all with real-time terminal visualization.

### Goal

Build a complete maze system that:
- Generates perfect or imperfect mazes
- Solves mazes using pathfinding algorithms
- Displays the process with animated visualization
- Exports results to a portable format

### Overview

The application uses the curses library for terminal graphics, allowing users to watch mazes being generated cell by cell and see the solution path animated. Two generation algorithms are available (DFS and Prim's), and BFS is used for solving.

---

## Instructions

### Requirements

- Python >= 3.13
- Unix/Linux terminal (curses support)
- Poetry (installed automatically)

### Installation

```bash
cd name_of_folder
make install
```

### Execution

```bash
# Run with default configuration
make run

# Run with custom config file
poetry run python a_maze_ing.py <config_file>
```

### Available Commands

| Command | Description |
|---------|-------------|
| `make install` | Install Poetry and dependencies |
| `make run` | Run with config.txt |
| `make build` | Build wheel package |
| `make clean` | Remove cache files |
| `make lint` | Run flake8 and mypy |
| `make lint-strict` | Strict type checking |

### Controls During Execution

| Key | Action |
|-----|--------|
| Q | Quit application |
| Ctrl+C | Force exit |

---

## Configuration File

### Format

The configuration uses `KEY=VALUE` syntax. One parameter per line. Lines starting with `#` are comments.

### Complete Structure

```
# Dimensions (required)
WIDTH=<integer>           # 11 < value < 350
HEIGHT=<integer>          # 11 < value < 120

# Entry and exit points (required, must be on border)
ENTRY=<row>,<col>
EXIT=<row>,<col>

# Output (required)
OUTPUT_FILE=<filename>

# Generation settings (required)
PERFECT=<True|False>      # True = no loops, False = loops allowed

# Optional settings
ALGO=<DFS|PRIM>           # Default: DFS
SEED=<integer>            # For reproducible generation
```

### Example Configuration

```
WIDTH=25
HEIGHT=25
ENTRY=0,0
EXIT=24,24
OUTPUT_FILE=maze.txt
PERFECT=True
ALGO=DFS
SEED=42
```

### Validation Rules

| Rule | Description |
|------|-------------|
| Dimensions | WIDTH: 11-349, HEIGHT: 11-119 |
| Border requirement | ENTRY and EXIT must be on maze edge |
| Uniqueness | ENTRY and EXIT must differ |
| Pattern check | ENTRY/EXIT cannot overlap central pattern |
| Algorithm | Must be "DFS" or "PRIM" |

### Output File Format

The output contains:
1. Hexadecimal grid (each char = wall config 0-F)
2. Entry coordinates
3. Exit coordinates
4. Solution path (N/S/E/W directions)

---

## Maze Generation Algorithm

### Chosen Algorithm: DFS (Depth-First Search)

We chose DFS (recursive backtracking) as our primary algorithm.

**How it works:**
1. Start at a cell, mark it visited
2. Randomly select an unvisited neighbor
3. Remove the wall between current and chosen cell
4. Move to the chosen cell, repeat
5. When stuck, backtrack until finding unvisited cells

### Why We Chose DFS

| Reason | Explanation |
|--------|-------------|
| Long corridors | Creates visually interesting winding paths |
| Simple implementation | Recursive approach is intuitive |
| Perfect mazes | Naturally produces mazes with single solution |
| Visual appeal | Step-by-step nature perfect for animation |
| Educational | Demonstrates recursion and graph traversal |

### Alternative: Prim's Algorithm

We also implemented Prim's algorithm for variety.

**How it works:**
1. Start with walls everywhere
2. Pick a cell, add its neighbors to frontier
3. Randomly pick a frontier cell, connect to maze
4. Add new neighbors to frontier, repeat

**Why included:** Produces different maze characteristics (more branching, shorter corridors).

### Solving Algorithm: BFS

BFS (Breadth-First Search) finds the shortest path.

**Why BFS:** Guarantees optimal path in unweighted graphs, always finds solution if exists.

---

## Reusable Components

### What Is Reusable

| Module | Component | Reuse Case |
|--------|-----------|------------|
| `core/Cell.py` | Cell class with wall bitmask | Any grid-based game |
| `core/matrix.py` | 2D grid management | Any matrix application |
| `core/enums.py` | Wall and Flags IntFlag enums | Bitwise state management |
| `algorithms/dfs.py` | DFS traversal | Graph problems |
| `algorithms/bfs.py` | BFS pathfinding | Shortest path problems |
| `algorithms/PrimAlgo.py` | Prim's algorithm | Spanning tree, procedural generation |
| `input_output/configParse.py` | Pydantic config parser | Any KEY=VALUE config |
| `input_output/output_file.py` | Hexadecimal serialization | Custom file formats |

### How to Reuse

```python
# Install package
pip install mazegen-1.0.0-py3-none-any.whl

# Import components
from mazegen.core import Cell, Matrix, Wall
from mazegen.algorithms import Dfs, Bfs, PrimAlgo

# Create a cell
cell = Cell(0, 0)
cell.remove_wall(Wall.TOP)
print(cell.has_wall(Wall.RIGHT))  # True

# Use in your project
# - Extend classes for custom behavior
# - Use algorithms with your own grid structures
```

### Wall Bitmask System

Each cell uses a 4-bit integer for walls:
- Bit 0 (1): LEFT
- Bit 1 (2): BOTTOM
- Bit 2 (4): RIGHT
- Bit 3 (8): TOP

Value 15 = all walls, Value 0 = no walls.

---

## Team and Project Management

### Team Members

| Name | Login | Role |
|------|-------|------|
| Mehdi Aouinati | maouinat | Core architecture & algorithms |
| Noamane Elhansali | nelhansa | Display system & visualization |

### Roles and Contributions

**Mehdi Aouinati (maouinat)**

| Task | Details |
|------|---------|
| Project structure | Set up initial architecture and file organization |
| Cell class | Implemented cell with wall bitmask management |
| Matrix class | Created 2D grid management system |
| Config parsing | Built Pydantic-based configuration validation |
| DFS algorithm | Developed recursive backtracking generation |
| BFS algorithm | Implemented shortest-path solver |
| Output file | Created hexadecimal maze export |

**Noamane Elhansali (nelhansa)**

| Task | Details |
|------|---------|
| Display system | Built complete curses-based visualization |
| Animation | Created real-time generation/solving animation |
| Color rendering | Implemented colored wall display |
| Prim's algorithm | Developed alternative generation method |
| MazeManager | Created main application controller |
| Layout design | Responsive window management |

**Shared Work**

| Task | Details |
|------|---------|
| Environment | Poetry setup, dependencies |
| Makefile | Build and run commands |
| Error handling | Input validation, edge cases |
| Integration | Connecting all components |
| Code adaptation | Adjusting interfaces between modules |
| Testing | Manual testing and debugging |

### Project Planning

**Initial Plan**

| Week | Tasks |
|------|-------|
| 1 | Project setup, Cell, Matrix |
| 2 | Config parsing, DFS algorithm |
| 3 | BFS solver, basic display |
| 4 | Polish, testing, documentation |

**How It Evolved**

| Change | Reason |
|--------|--------|
| Display extended | Curses complexity underestimated |
| Added Prim's | Wanted algorithm variety |
| Central pattern added | Visual enhancement |
| Seed support | Reproducibility feature |
| More integration time | Connecting display with algorithms |

### What Worked Well

| Aspect | Why |
|--------|-----|
| Clear ownership | Each person had defined modules |
| Modular design | Changes didn't break other parts |
| Early structure | Initial architecture remained stable |
| Regular sync | Prevented major conflicts |

### What Could Be Improved

| Aspect | How |
|--------|-----|
| extra colors | add different color to pattern |   
| Documentation | Document during development |

### Tools Used

| Tool | Purpose |
|------|---------|
| Git/GitHub | Version control |
| VS Code | Development environment |
| Poetry | Dependency management |
| Flake8 | Code linting |
| Mypy | Type checking |
| Pydantic | Data validation |
| curses | Terminal UI |

---

## Advanced Features

### Multiple Generation Algorithms

- **DFS**: Default, creates long winding corridors
- **Prim's**: Alternative, creates more branching paths

Select via config: `ALGO=DFS` or `ALGO=PRIM`

### Display Features

| Feature | Description |
|---------|-------------|
| Real-time animation | Watch generation step by step |
| Colored walls | Different colors for visual appeal |
| Solution path | Animated shortest path display |
| Status panel | Shows current operation |
| Responsive | Adapts to terminal size |

### Seed Support

Set `SEED=<number>` for reproducible maze generation. Same seed = same maze.

### Central Pattern

Decorative pattern in maze center. Entry/exit cannot overlap with it.

---

## Resources

### Documentation

- [Maze Generation Algorithms - Wikipedia](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Python curses Documentation](https://docs.python.org/3/library/curses.html)
- [Depth-First Search - Wikipedia](https://en.wikipedia.org/wiki/Depth-first_search)
- [Prim's Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Prim%27s_algorithm)
- [Breadth-First Search - Wikipedia](https://en.wikipedia.org/wiki/Breadth-first_search)

### Tutorials

- [Jamis Buck - Maze Generation with Recursive Backtracking](https://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracking)
- [Think Labyrinth - Maze Algorithm Comparison](http://www.astrolog.org/labyrnth/algrithm.htm)

### AI Usage

AI tools (GitHub, Claude) were used for:

- **Explain cocepts** : explain some concepts and help understanding with some exercieses 
- **Code suggestions**: Minor improvements and best practices

**Important:** All algorithms, architecture, and core logic were designed and implemented by team members.

---

## Project Structure

```
folder_name/
├── a_maze_ing.py              # Entry point
├── config.txt                 # Default config
├── maze.txt                   # Output file
├── Makefile                   # Build commands
├── pyproject.toml             # Poetry config
├── mazegen/
│   ├── __init__.py
│   ├── algorithms/
│   │   ├── bfs.py             # BFS solver
│   │   ├── dfs.py             # DFS generator
│   │   └── PrimAlgo.py        # Prim's generator
│   ├── core/
│   │   ├── Cell.py            # Cell class
│   │   ├── enums.py           # Wall/Flags enums
│   │   └── matrix.py          # Grid management
│   ├── display/
│   │   ├── GenerationMaze.py
│   │   ├── InputController.py
│   │   ├── MazeRenderer.py
│   │   ├── render_maze.py
│   │   ├── SolveRenderer.py
│   │   └── StatusPanel.py
│   ├── input_output/
│   │   ├── configParse.py     # Config parser
│   │   └── output_file.py     # File output
│   └── maze/
│       ├── Flags.py
│       ├── maze.py
│       └── MazeManager.py
└── README.md
```
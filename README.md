# A_Maze_Ing - Maze Generation & Solving Project

**Authors:** nelhansa, maouinat  
**School:** 42  
**Project Type:** Maze Generation and Solving Application

---

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Algorithms](#algorithms)
- [Architecture](#architecture)
- [Requirements](#requirements)
- [Development](#development)

---

## 🎯 Project Overview

**A_Maze_Ing** is a Python-based maze generation and solving application developed for the 42 School curriculum. The project combines two core functionalities:

1. **Maze Generation** - Creating complex mazes using sophisticated algorithms
2. **Maze Solving** - Finding optimal paths through generated mazes

The application features an interactive terminal-based GUI using `curses` library, allowing users to visualize maze generation in real-time and observe solving algorithms in action.

---

## ✨ Features

- **Multiple Generation Algorithms**
  - Depth-First Search (DFS)
  - Prim's Algorithm
  
- **Multiple Solving Algorithms**
  - Breadth-First Search (BFS)
  
- **Interactive Terminal UI**
  - Real-time maze visualization with color-coded output
  - Responsive design with resizable windows
  - Live pattern display during generation
  
- **Configurable Parameters**
  - Custom maze dimensions (width, height)
  - Adjustable entry and exit points
  - Perfect vs. Imperfect maze generation
  - Seed support for reproducible mazes
  
- **Output Generation**
  - Maze export to text files
  - Solution path visualization

---

## 📁 Project Structure

```
maze_project/
├── A_Maze_Ing/                    # Main package
│   ├── __init__.py
│   ├── algorithms/                # Maze generation & solving algorithms
│   │   ├── __init__.py
│   │   ├── bfs.py                 # Breadth-First Search solver
│   │   ├── dfs.py                 # Depth-First Search generator
│   │   └── PrimAlgo.py            # Prim's algorithm generator
│   ├── core/                       # Core data structures
│   │   ├── __init__.py
│   │   ├── Cell.py                # Individual cell representation
│   │   ├── enums.py               # Wall enumerations (TOP, RIGHT, BOTTOM, LEFT)
│   │   └── matrix.py              # 2D grid management & maze matrix
│   ├── display/                    # UI and visualization
│   │   ├── __init__.py
│   │   ├── GenerationMaze.py      # Maze generation display handler
│   │   ├── InputController.py     # User input/keyboard control
│   │   ├── MazeRenderer.py        # Maze rendering engine
│   │   ├── render_maze.py         # Main display class
│   │   ├── SolveRenderer.py       # Maze solution visualization
│   │   └── StatusPanel.py         # Status/info panel display
│   ├── input_output/              # Configuration & file I/O
│   │   ├── __init__.py
│   │   ├── config.txt             # Configuration file
│   │   ├── configParse.py         # Configuration parser with validation
│   │   └── output_file.py         # Output file handler
│   ├── maze/                       # Maze management
│   │   ├── __init__.py
│   │   ├── Flags.py               # Display flag constants
│   │   ├── maze.py                # Main maze class
│   │   └── MazeManager.py         # Maze lifecycle manager
│   └── others/                     # Miscellaneous utilities
│       └── __inti__.py
├── main.py                         # Application entry point
├── config.txt                      # Default configuration
├── requirements.txt                # Python dependencies
├── Makefile                        # Build and development tasks
├── maze.txt                        # Generated maze output
└── README.md                       # This file
```

---

## 📦 Core Components

### **algorithms/**
- **dfs.py** - Depth-First Search maze generation with optional pattern injection
- **bfs.py** - Breadth-First Search maze solving with path reconstruction
- **PrimAlgo.py** - Prim's algorithm for alternative maze generation

### **core/**
- **Cell.py** - Represents individual maze cells with wall bitmask (0-15)
  - Methods: `remove_wall()`, `add_wall()`, `has_wall()`, `seen()`
- **matrix.py** - 2D grid management
  - Methods: `generate_grid()`, `add_pattern()`, `check_entry_exit()`
- **enums.py** - Wall direction constants using bit flags

### **display/**
- **render_maze.py** - Main Display class managing windows and rendering
- **GenerationMaze.py** - Generation phase visualization
- **SolveRenderer.py** - Solution path visualization
- **MazeRenderer.py** - General maze rendering
- **InputController.py** - Keyboard input handling
- **StatusPanel.py** - Status information display

### **input_output/**
- **configParse.py** - Pydantic-based configuration parsing with validation
- **output_file.py** - Maze output writing

### **maze/**
- **MazeManager.py** - Main application manager
  - Handles CLI args validation
  - Config parsing
  - Display initialization
  - Main event loop with curses
- **maze.py** - Core maze data structure
- **Flags.py** - Display control flags

---

## ⚙️ Installation

### Prerequisites
- Python 3.8+
- Unix/Linux terminal (curses-compatible)

### Setup

```bash
# Clone/navigate to project directory
cd maze_project

# Install dependencies
make install
```

Or manually:
```bash
pip install -r requirements.txt
```

---

## 🔧 Configuration

Edit `config.txt` to customize maze generation:

```plaintext
WIDTH=13                    # Maze width (10-350)
HEIGHT=12                   # Maze height (10-120)
ENTRY=0,0                   # Entry point (row,col)
EXIT=3,5                    # Exit point (row,col)
OUTPUT_FILE=maze.txt        # Output filename
PERFECT=True                # Perfect maze (no loops) or imperfect
ALGO=DFS                    # Algorithm: DFS or PRIM
SEED=42                     # Optional: reproducible randomness
```

**Validation Rules:**
- `WIDTH`: 10 < WIDTH < 350
- `HEIGHT`: 10 < HEIGHT < 120
- `ENTRY`/`EXIT`: Must be within maze boundaries and outside the central pattern
- `ALGO`: Must be "DFS" or "PRIM"
- `PERFECT`: Boolean (True/False)

---

## 🚀 Usage

### Run the Application

```bash
# Using Makefile
make run

# Or directly
python main.py config.txt
```

### Makefile Commands

```bash
make install        # Install dependencies
make run           # Run application with config.txt
make clean         # Clean cache files
make lint          # Run flake8 and mypy checks
make lint-strict   # Run strict type checking
```

### Interactive Controls

During execution:
- **Arrow Keys**: Navigate the maze
- **ESC/Q**: Quit application
- **Window Resize**: Automatically handled
- **CTRL+C**: Force quit

---

## 🧮 Algorithms

### Maze Generation

#### **DFS (Depth-First Search)**
- Recursive backtracking algorithm
- Creates perfect mazes with long corridors
- Optional randomness for imperfect mazes
- Wall removal based on neighbor traversal

#### **Prim's Algorithm**
- Alternative generation method
- Good for creating well-connected mazes
- Requires tree structure maintenance

### Maze Solving

#### **BFS (Breadth-First Search)**
- Finds shortest path from entry to exit
- Uses queue-based exploration
- Path reconstruction using parent tracking
- Direction encoding: N (North), S (South), E (East), W (West)

---

## 🏗️ Architecture

### Design Patterns

1. **Manager Pattern** - `MazeManager` coordinates workflow
2. **Factory Pattern** - `Matrix.create_cell()` for cell creation
3. **Validator Pattern** - Pydantic models for configuration validation

### Data Flow

```
config.txt → ConfigParse → MazeManager → Matrix → Display
                                  ↓
                            Algorithm (DFS/PRIM)
                                  ↓
                         Maze Rendering & UI
```

### Cell Representation

Cells use a 4-bit wall bitmask:
- Bit 0: TOP wall
- Bit 1: RIGHT wall
- Bit 2: BOTTOM wall
- Bit 3: LEFT wall

Value 15 (binary 1111) = all walls present  
Value 0 (binary 0000) = all walls removed

---

## 📋 Requirements

```
flake8==7.3.0       # Code linting
mypy==1.19.1        # Static type checking
pydantic==2.12.5    # Data validation
```

---

## 🔍 Development

### Code Quality

Run linting and type checking:

```bash
make lint           # Standard checks
make lint-strict    # Strict type checking with Pylance
```

### File Organization

- **Type hints** used throughout for static analysis
- **Docstrings** for public methods
- **Modular design** for easy extension
- **Separation of concerns** - algorithms, display, I/O, core logic

### Adding New Algorithms

1. Create new file in `algorithms/` directory
2. Implement generation or solving interface
3. Integrate with `MazeManager`
4. Add to configuration validation

---

## 🎨 Display Features

- **Color-coded walls** (Green, Blue, Yellow, Red, Cyan, Magenta, White)
- **Real-time visualization** during maze generation
- **Solution highlighting** for found paths
- **Status panel** showing current operation
- **Resizable windows** adapting to terminal size
- **Central pattern** decoration in generated mazes

---

## 🐛 Error Handling

The application includes robust error handling:
- Configuration validation with clear error messages
- Entry/Exit boundary checks
- Pattern collision detection
- Terminal screen validation
- Graceful keyboard interrupt handling

---

## 📝 Notes

- **Curses Compatibility**: Project requires Unix/Linux environments
- **Terminal Size**: Minimum terminal size recommended for proper display
- **Performance**: Maze generation speed depends on algorithm and dimensions
- **Random Seed**: Optional seed parameter for deterministic maze generation

---

## 📚 Future Enhancements

- Additional maze algorithms (Eller's, Wilson's)
- A* pathfinding solver
- Maze persistence and loading
- Configurable color schemes
- Web-based visualization

---

## 📄 License

42 School Project

---

**Developed for 42 School Curriculum**

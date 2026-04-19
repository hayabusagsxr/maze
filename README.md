# Terminal Maze

A quick guide to running, customizing, and understanding the Python terminal maze generator and solver.

---

## Environment Setup

Before starting, ensure you have installed:
- Python (3.6 or higher recommended): https://www.python.org/downloads/
- Git: https://git-scm.com/downloads

Clone the repository and navigate to the project folder:

```bash
git clone https://github.com/hayabusagsxr/maze.git
cd maze
```

Note: This project uses only Python's standard library. There are zero external dependencies.

---

## Running the Project

```bash
python maze.py
--or
python3 maze.py
```

---

## How the Project Works

1. Creates a maze using the Recursive Backtracker Algorithm.
2. DFS - Animates Depth-First Search. Goes around and explores every single dead end before finding the exit.
3. BFS - Animates Breadth-First Search. Calculates the perfect route and walks it with 0 mistakes.

---

## Customization 

If you want to change the size of the maze, find this line, and proceed to change the values:

```bash
if __name__ == "__main__":
    maze = Maze(35, 17) # <-- Change width and height here
```

!!! The grid logic requires odd numbers. If there is a even number typed in, the script will auto increment it by 1 to avoid breaking the maze.


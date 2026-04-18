import os
import time
import random
from collections import deque

WALL = '#'
PATH = ' '


class Maze:
    def __init__(self, width=41, height=21):
        self.w = width if width % 2 != 0 else width + 1
        self.h = height if height % 2 != 0 else height + 1
        self.grid = [[WALL for _ in range(self.w)] for _ in range(self.h)]
        self.start = (1, 1)
        self.end = (self.w - 2, self.h - 2)

    def generate(self):
        def carve(x, y):
            self.grid[y][x] = PATH
            dirs = [(0, -2), (0, 2), (-2, 0), (2, 0)]
            random.shuffle(dirs)

            for dx, dy in dirs:
                nx, ny = x + dx, y + dy
                if 1 <= nx < self.w - 1 and 1 <= ny < self.h - 1 and self.grid[ny][nx] == WALL:
                    self.grid[y + dy // 2][x + dx // 2] = PATH
                    carve(nx, ny)

        carve(self.start[0], self.start[1])
        self.grid[self.end[1]][self.end[0]] = PATH

    def solve_bfs(self):
        queue = deque([(self.start[0], self.start[1], [])])
        visited = {self.start}

        while queue:
            x, y, path = queue.popleft()
            if (x, y) == self.end:
                return path + [(x, y)]

            for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
                nx, ny = x + dx, y + dy
                if self.grid[ny][nx] == PATH and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append((nx, ny, path + [(x, y)]))
        return []

    def solve_dfs(self):
        stack = [(self.start[0], self.start[1])]
        visited = {self.start}
        path_history = []

        while stack:
            x, y = stack[-1]
            path_history.append((x, y))

            if (x, y) == self.end:
                return path_history

            neighbors = []
            for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
                nx, ny = x + dx, y + dy
                if self.grid[ny][nx] == PATH and (nx, ny) not in visited:
                    neighbors.append((nx, ny))

            if neighbors:
                nx, ny = random.choice(neighbors)
                visited.add((nx, ny))
                stack.append((nx, ny))
            else:
                stack.pop()

        return path_history

    def animate(self, path, speed=0.05, title=""):
        clear = lambda: os.system('cls' if os.name == 'nt' else 'clear')

        for step in path:
            clear()
            if title:
                print(f"\033[93m{title}\033[0m\n")

            for y in range(self.h):
                row = ""
                for x in range(self.w):
                    if (x, y) == step:
                        row += "\033[92mO\033[0m "
                    elif (x, y) == self.start:
                        row += "\033[94mS\033[0m "
                    elif (x, y) == self.end:
                        row += "\033[91mE\033[0m "
                    elif self.grid[y][x] == WALL:
                        row += f"{WALL} "
                    else:
                        row += "  "
                print(row)
            time.sleep(speed)


if __name__ == "__main__":
    maze = Maze(35, 17)
    maze.generate()

    # 1. Run DFS
    path_dfs = maze.solve_dfs()
    t0 = time.time()
    maze.animate(path_dfs, speed=0.02, title="Solving via DFS...")
    t1 = time.time()

    print("\n\033[92mDFS Complete!\033[0m")
    print(f"Total steps taken: {len(path_dfs)}")
    print(f"Watch time: {t1 - t0:.2f} seconds\n")

    print("Switching to BFS in 3 seconds...")
    time.sleep(3)

    # 2. Run BFS
    path_bfs = maze.solve_bfs()
    t2 = time.time()
    maze.animate(path_bfs, speed=0.08, title="Solving via BFS...")
    t3 = time.time()

    print("\n\033[92mBFS Complete!\033[0m")
    print(f"Total steps taken: {len(path_bfs)}")
    print(f"Watch time: {t3 - t2:.2f} seconds\n")

    # Time Complexity
    print("--- Which is better? ---")
    print("Mathematically, both are O(N) because in the absolute worst case, both algorithms check every single cell.")
    print(
        "Practically, BFS wins. It expands evenly and stops the exact second it hits the exit. DFS stubbornly walks all the way down every single dead end before turning around.\n")
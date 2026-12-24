from typing import Any, IO
import numpy as np
import numpy.typing as npt

from .solving_algorithms.hand_on_wall import hand_on_wall_solver
from .solving_algorithms.bfs import bfs, convert_directions_to_string
from .generating_algorithms.dfs import dfs
from .generating_algorithms.kruskal import kruskal
from .visualizer.ascii_maze import draw_maze

class Maze():
    def __init__(self, mazeobj: dict[str, Any]) -> None:
        self.mazeobj = mazeobj
        self.maze = self.create_maze()
        self.solved_path = self.solve_maze()
        self.create_output_file(self.maze)

    def get_maze_dimentions(self) -> tuple[int, int]:
        print(f'Maze dimensions: (height, width) = ({self.mazeobj["HEIGHT"]}, {self.mazeobj["WIDTH"]})')
        return (self.mazeobj['HEIGHT'], self.mazeobj['WIDTH'])

    def create_maze(self) -> npt.NDArray[np.int_]:
        # (height, width, 4) array, walls in the order N, E, S, W
        if self.mazeobj["ALGORITHM"] == "KRUSKAL":
            return kruskal(self.mazeobj)
        return dfs(self.mazeobj).astype(int)
    
    def create_example_maze(self, filename):
        with open(filename, 'r', encoding='utf-8') as file:
            lines = [line.strip() for line in file if line.strip()]
            h = len(lines)
            w = len(lines[0]) // 4
            maze = np.zeros((h, w, 4), dtype=int)
            for i, line in enumerate(lines):
                for j in range(w):
                    cell = line[j*4:(j+1)*4]
                    maze[i, j] = np.array(list(cell), dtype=int)
        return maze

    def create_output_file(self, content) -> IO:
        output = self.mazeobj["OUTPUT_FILE"]
        entry_x, entry_y = self.mazeobj["ENTRY"]
        exit_x, exit_y = self.mazeobj["EXIT"]
        with open(output, 'w', encoding='utf-8') as outfile:
            # N = 1, E = 2, S = 4, W = 8
            weights = np.array([1, 2, 4, 8])
            maze2d = np.sum(content * weights, axis=2)
            maze_hex = np.vectorize(lambda x: format(x, 'X'))(maze2d)
            maze_str = '\n'.join(''.join(row) for row in maze_hex)
            outfile.write(maze_str)
            outfile.write("\n\n")
            outfile.write(f"{entry_x},{entry_y}\n")
            outfile.write(f"{exit_x},{exit_y}\n")
            outfile.write(self.solved_path)
        return outfile

    def print_maze_from_file(self, filename):
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            print(content)
        return
    
    
    
    def show(self) -> None:
        """Print the maze; the solution only if SHOW_PATH is set"""
        path = self.solved_path if self.mazeobj["SHOW_PATH"] else ""
        print(draw_maze(self.maze, self.get_cell("ENTRY"),
                        self.get_cell("EXIT"), path))

    def get_cell(self, key: str) -> tuple[int, int]:
        """Convert ENTRY or EXIT from (x, y) to the solvers' (row, column)"""
        x, y = self.mazeobj[key]
        height, width, _ = self.maze.shape
        if x >= width or y >= height:
            raise ValueError(f"{key} ({x},{y}) is outside the maze")
        return (y, x)

    def solve_maze(self) -> str:
        entry = self.get_cell("ENTRY")
        exitm = self.get_cell("EXIT")
        # bfs also tells us whether there is a path at all
        # (there is none if ENTRY or EXIT is inside the 42 logo)
        path, _ = bfs(self.maze, entry, exitm)
        if path is None:
            raise ValueError("There is no path from ENTRY to EXIT")
        if (self.mazeobj.get("SOLVER") == "hands_on_wall"
                and self.mazeobj["PERFECT"]):
            # this solver expects the walls in the order W, S, E, N
            return hand_on_wall_solver(self.maze[:, :, ::-1], entry, exitm)
        return convert_directions_to_string(path)

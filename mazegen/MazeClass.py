from typing import Any, IO
import numpy as np
import numpy.typing as npt

from .solving_algorithms.hand_on_wall import hand_on_wall_solver
from .solving_algorithms.bfs import bfs

class Maze():
    def __init__(self, mazeobj: dict[str, Any]) -> None:
        self.mazeobj = mazeobj
        # here we need to call a function that generates the maze
        # maze = self.create_maze()
        self.example_maze = self.create_example_maze("np_maze.txt") #remove this example once we have the real maze
        self.solved_path = self.solve_maze()
        self.create_output_file(self.example_maze) #insert the real maze instead of the example maze

    def get_maze_dimentions(self) -> tuple[int, int]:
        print(f'Maze dimensions: (height, width) = ({self.mazeobj["HEIGHT"]}, {self.mazeobj["WIDTH"]})')
        return (self.mazeobj['HEIGHT'], self.mazeobj['WIDTH'])

    def create_maze(self) -> npt.NDArray[np.int_]:
        width = self.mazeobj['WIDTH']
        height = self.mazeobj['HEIGHT']
        brick_maze = np.full((height, width), 15)
        return brick_maze
    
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
            weights = np.array([8,4,2,1])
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
    
    
    
    def solve_maze(self):
        path = ""
        try:
            if self.mazeobj["SOLVER"] == "hands_on_wall" and self.mazeobj["PERFECT"]:
                path = hand_on_wall_solver(self.example_maze, self.mazeobj["ENTRY"], self.mazeobj["EXIT"])
            else:
                path = bfs(self.example_maze, self.mazeobj["ENTRY"], self.mazeobj["EXIT"])
        except KeyError:
            path = bfs(self.example_maze, self.mazeobj["ENTRY"], self.mazeobj["EXIT"])

        return path

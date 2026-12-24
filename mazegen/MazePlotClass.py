# -*- coding: utf-8 -*-
"""
Created on Fri Apr 24 16:32:12 2026

@author: Vagrant
"""

import numpy as np
import numpy.typing as npt
import matplotlib.pyplot as plt
from collections import deque


class MazePlot:
    def __init__(self, maze_array: npt.NDArray, entry: tuple, exitm: tuple) -> None:
        """
        maze_array: (height, width, 4) numpy array in which a block of four
        defines a cell and each value in [North, South, East, West]
        tells if a wall is there or not: 
        1 ... wall is closed
        0 ... wall is open
        """
        self.maze = maze_array
        self.height, self.width, _ = maze_array.shape
        self.entry = entry
        self.exit = exitm
        self.fig, self.ax = plt.subplots(figsize=(self.width, self.height))
#        plt.gca().invert_yaxis()
        self.grid_init()
    
    def grid_init(self):
        """Initialize a rectangular grid."""
        self.ax.set_xlim(0, self.width)
        self.ax.set_ylim(0, self.height)
        self.ax.set_aspect('equal') # cells are still squares if height != width
        self.ax.invert_yaxis()
        self.ax.axis('off')
        self.ax.set_facecolor('#f0f0f0') # Light gray background
#        self.draw_walls()
    
    def logo() -> npt.NDArray:
        arr_logo = np.array([
            [[1, 1, 1, 1], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]],
            [[1, 1, 1, 1], [0, 0, 1, 1], [0, 0, 1, 0], [0, 0, 0, 0], [1, 0, 1, 0], [1, 0, 1, 0], [1, 1, 1, 1]],
            [[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [0, 1, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]],
            [[0, 0, 0, 0], [1, 1, 0, 0], [1, 1, 1, 1], [0, 1, 0, 1], [0, 1, 0, 1], [1, 0, 1, 1], [1, 0, 1, 0]],
            [[0, 0, 0, 0], [0, 1, 0, 0], [1, 1, 1, 1], [0, 1, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]]
            ])
        return arr_logo
    
    def maze_closed(self):
        return np.ones(self.maze.shape)
    
    def drawing_mode(): # fill an empty fig or carve passages
        pass
    
    def draw_walls(self): # -> tuple(list, tuple):
        """
        sides: 
        0...North/top
        1...East/right
        2...South/bottom
        3...West/left
        """
#        self.ax.clear()
#        self.ax.invert_yaxis()
#        self.ax.axis('off')
#        self.ax.set_facecolor('#f0f0f0')
        cell_size = 1.0
        lines = []
        for y in range(self.height):
            for x in range(self.width):
                north = self.maze[y, x, 0]
                east = self.maze[y, x, 1]
                south = self.maze[y, x, 2]
                west = self.maze[y, x, 3]
                if north:
                    lines.append(((x, y), (x + 1, y)))
                  #  self.ax.text(cx, cy, f'{(cx, cy + 1), (cx + 1, cy + 1)}')
                if east:
                    lines.append(((x + 1, y), (x + 1, y + 1)))
                if south:
                   lines.append(((x, y + 1), (x + 1, y + 1)))
                if west:
                    lines.append(((x, y), (x, y + 1)))
        for cx, cy in lines:
            self.ax.plot((cx[0], cy[0]), (cx[1], cy[1]), color='black', linewidth=4)
        
        # Mark entry and exit
        entrypoint = (self.entry[1] + 0.5, self.entry[0] + 0.5)
        exitpoint = (self.exit[1]  + 0.5, self.exit[0] + 0.5)
        self.ax.scatter(entrypoint[0], entrypoint[1], color='lightgreen', s=100, zorder=3, label='entry')
        self.ax.scatter(exitpoint[0], exitpoint[1], color='red',
                        s=100, zorder=3, label='exit')
#        return lines, (entrypoint, exitpoint)

#     def animate_drawing_walls(self) -> None:
#         """
#         sides: 
#         0...North/top
#         1...East/right
#         2...South/bottom
#         3...West/left
#         """
#         self.ax.clear()
#         self.ax.invert_yaxis()
#         self.ax.axis('off')
#         cell_size = 1.0
#         cell_x = []
#         cell_y = []
#         for y in range(self.height):
#              for x in range(self.width):
#                 north = self.maze[y, x, 0]
#                 east = self.maze[y, x, 1]
#                 south = self.maze[y, x, 2]
#                 west = self.maze[y, x, 3]
#                 if north:
#                     cell_x.append((x, x + 1))
#                     cell_y.append((y, y))
#                 if east:
#                     cell_x.append((x + 1, x + 1))
#                     cell_y.append((y, y + 1))
#                 if south:
#                     cell_x.append((x, x + 1))
#                     cell_y.append((y + 1, y + 1))
#                 if west:
#                     cell_x.append((x, x))
#                     cell_y.append((y, y + 1))
# #        for i in range(len(cell_x)):
#         self.ax.plot(cell_x, cell_y, color='pink', linewidth=4)
# #            plt.pause(0.1)
#         entrypoint = (self.entry[1] + 0.5, self.entry[0] + 0.5)
#         exitpoint = (self.exit[1]  + 0.5, self.exit[0] + 0.5)
#         self.ax.scatter(entrypoint[0], entrypoint[1], color='lightgreen',
#                         s=100, zorder=3, label='entry')
#         self.ax.scatter(exitpoint[0], exitpoint[1], color='red', 
#                         s=100, zorder=3, label='exit')

    def carve_passages():
        pass
    
    def animate_wall_opening(self, y, x, direction):
        """Open a specific wall and update the display."""
        self.maze[y, x, direction] = 1
        self.draw_walls()
        plt.pause(0.01)
    
    def interactive(set_interactive: bool) -> None:
        if set_interactive is True:
            plt.ion() # enables interactive mode
        else:
            plt.ioff() # self.plt.ioff() # diables interactive mode

    def draw_simple(self) -> None:
        self.drawing_mode()
        self.draw_walls()
        self.show()

    def draw_thick_walls(self) -> None:
        pass

    def show(self) -> None: # ??? je treba...??
        plt.show()

# Utility: neighbors of a cell given maze_closed
def neighbors(y, x, maze: npt.NDArray):
    height, width = maze.height, maze.width
    directions = [(-1, 0), (0, 1), (1, 0), (0,-1)]
    for s, (dy, dx) in enumerate(directions):
        new_y, new_x = y + dy, x + dx
        if 0 <= new_y < height and 0 <= new_x < width and maze[y, x, s] == 0:
            yield (new_y, new_x)

def bfs(maze: npt.NDArray, entry: tuple, exitm: tuple):
    """
    BREADTH-FIRST ALGORITHM to find the shortest path through the maze
    MAZE: a (height, width, 4) numpy array
    ENTRY: a tuple; where you enter the maze
    EXITM: s tuple; where you are going to
    Returns: 
    PATH: the shortest path from entry to exitm as a list of coordinates and
    VISITED_IN_ORDER: the order in which the cells were visited, also as a list
    of coordinates (animation is not happening here, though)
    """
    height, width = maze.height, maze.width
    q = deque([entry])
    prev = {entry: None}
    visited_in_order = [entry]
    while q:
        current = q.popleft()
        if current == exitm:
            break
        for nb in neighbors(current[0], current[1], maze):
            if nb not in prev:
                prev[nb] = current
                q.append(nb)
                visited_in_order.append(nb)
    # reconstruct path
    if exitm not in prev:
        return None, visit_order
    path = []
    current = exitm
    while current is not None:
        path.append(current)
        current = prev[current]
    path.reverse()
    return path, visited_in_order


if __name__ == '__main__':
#     arr = np.array([
#         [[1, 0, 0, 1], [1, 0, 0, 0], [1, 1, 1, 0], [1, 1, 0, 1]], 
#         [[0, 1, 1, 1], [0, 1, 0, 0], [1, 0, 0, 1], [0, 1, 0, 0]],
#         [[1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 0, 1], [0, 1, 1, 1]],
#         [[0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 0], [1, 1, 1, 0]]
#         ])
#     entry = (0, 0)
#     exitm = (0, 3)
#     maze = MazePlot(arr, entry, exitm)
#     maze.grid_init()
# #    print(maze.maze_closed())
#     maze.draw_walls()
# #    maze.animate_drawing_walls()
# #     path, order = bfs(maze, entry, exitm)
# # #   draw visited cells and the path
# #     print(f'\033[0;96mPATH:\033[0;0m\n{path}')
# #     print(f'\033[0;96mORDER:\033[0;0m\n{order}')
# #     visited_scatter = ax.scatter([], [], c='skyblue', s=80, zorder=2, alpha=0.6)
# #     frontier_scatter = ax.scatter([], [], c='blue', s=40, zorder=3)
# #     path_line, = ax.plot([], [], color='orange', linewidth=3, zorder=4)
#     maze.show()
    
    arr_rect = np.array([
        [[1, 0, 0, 1], [1, 0, 0, 0], [1, 0, 1, 0], [1, 0, 0, 0], [1, 1, 0, 0]], 
        [[0, 1, 1, 1], [0, 1, 0, 0], [1, 0, 0, 1], [0, 1, 0, 0], [1, 1, 0, 1]],
        [[1, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 1], [0, 1, 0, 0]],
        [[0, 0, 0, 1], [0, 1, 1, 1], [0, 0, 0, 1], [1, 0, 0, 0], [1, 1, 0, 0]],
        [[0, 0, 0, 1], [0, 1, 0, 1], [0, 0, 1, 1], [0, 1, 0, 1], [0, 1, 0, 1]],
        [[0, 0, 1, 1], [0, 1, 0, 0], [0, 0, 0, 1], [0, 1, 1, 1], [0, 1, 0, 1]],
        [[0, 0, 1, 1], [0, 1, 1, 0], [0, 0, 1, 0], [1, 0, 1, 0], [0, 1, 1, 0]]
        ]) 
    entry_rect = (5, 2)
    exitm_rect = (0, 3)
    maze_rect = MazePlot(arr_rect, entry_rect, exitm_rect)
    maze_rect.grid_init()
#    print(maze.maze_closed())
    maze_rect.draw_walls()
#    maze.animate_drawing_walls()
#    path_rect, order_rect = bfs(maze_rect, entry_rect, exit_rect)
    maze_rect.show()

    arr_with_logo = np.zeros([7, 9, 4])
    height, width, _ = arr_with_logo.shape
    x =  ((height - 5) // 2)
    y = ((width - 7) // 2)
    arr_with_logo[y : (y + 5), x : (x + 7)] = np.array([
        [[1, 1, 1, 1], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]],
        [[1, 1, 1, 1], [0, 0, 1, 1], [0, 0, 1, 0], [0, 0, 0, 0], [1, 0, 1, 0], [1, 0, 1, 0], [1, 1, 1, 1]],
        [[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [0, 1, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]],
        [[0, 0, 0, 0], [1, 1, 0, 0], [1, 1, 1, 1], [0, 1, 0, 1], [0, 1, 0, 1], [1, 0, 1, 1], [1, 0, 1, 0]],
        [[0, 0, 0, 0], [0, 1, 0, 0], [1, 1, 1, 1], [0, 1, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]]
        ])
    entry_with_logo = (5, 2)
    exitm_with_logo = (0, 3)
    maze_with_logo = MazePlot(arr_with_logo, entry_with_logo, exitm_with_logo)
    maze_with_logo.grid_init()
    maze_with_logo.draw_walls()
#    maze.animate_drawing_walls()
#    path_rect, order_rect = bfs(maze_rect, entry_rect, exit_rect)
    maze_with_logo.show()
    
#     arr_logo = np.array([
#         [[1, 1, 1, 1], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]],
#         [[1, 1, 1, 1], [0, 0, 1, 1], [0, 0, 1, 0], [0, 0, 0, 0], [1, 0, 1, 0], [1, 0, 1, 0], [1, 1, 1, 1]],
#         [[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [0, 1, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]],
#         [[0, 0, 0, 0], [1, 1, 0, 0], [1, 1, 1, 1], [0, 1, 0, 1], [0, 1, 0, 1], [1, 0, 1, 1], [1, 0, 1, 0]],
#         [[0, 0, 0, 0], [0, 1, 0, 0], [1, 1, 1, 1], [0, 1, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]]
#         ])
#     entry_logo = (5, 2)
#     exitm_logo = (0, 3)
#     maze_logo = MazePlot(arr_logo, entry_logo, exitm_logo)
#     maze_logo.grid_init()
# #    print(maze.maze_closed())
#     maze_logo.draw_walls()
# #    maze.animate_drawing_walls()
# #    path_rect, order_rect = bfs(maze_rect, entry_rect, exit_rect)
#     maze_logo.show()    
                # if north:
                #     self.ax.plot(((x, y), (x + 1, y)), 'k-', 
                #                  linewidth=4)
                # if east:
                #     self.ax.plot((x + 1, y), (x + 1, y + 1), 'k-', 
                #                  linewidth=4)
                # if south:
                #     self.ax.plot((x, y + 1), (x + 1, y + 1), 'k-', 
                #                  linewidth=4)
                # if west:
                #     self.ax.plot((x, y), (x, y + 1), 'k-', 
                #                  linewidth=4)
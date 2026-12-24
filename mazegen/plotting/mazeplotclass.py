# -*- coding: utf-8 -*-
"""
Created on Fri Apr 24 16:32:12 2026

@author: Vagrant
"""

import numpy as np
import matplotlib.pyplot as plt
#import matplotlib.animation as animation

class MazePlot:
    def __init__(self, maze_array, entry: tuple, exitm: tuple) -> None:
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
        plt.gca().invert_yaxis()
        self.grid_init()
    
    def grid_init(self):
        """Initialize a rectangular grid."""
        self.ax.set_xlim(0, self.width)
        self.ax.set_ylim(0, self.height)
        self.ax.set_aspect('equal') # cells are still squares if height != width
        self.ax.invert_yaxis()
        self.ax.axis('off')
#        self.draw_walls()
    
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
        self.ax.clear()
        self.ax.invert_yaxis()
        self.ax.axis('off')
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


if __name__ == '__main__':
    arr = np.array([[[1, 0, 0, 1], [1, 0, 0, 0], [1, 1, 1, 0], [1, 1, 0, 1]], 
                 [[0, 1, 1, 1], [0, 1, 0, 0], [1, 0, 0, 1], [0, 1, 0, 0]],
                [[1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 0, 1], [0, 1, 1, 1]],
                [[0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 0], [1, 1, 1, 0]]])
    arr_rect = np.array([[[1, 0, 0, 1], [1, 0, 0, 0], [1, 1, 1, 0], [1, 1, 0, 1]], 
                 [[0, 1, 1, 1], [0, 1, 0, 0], [1, 0, 0, 1], [0, 1, 0, 0]],
                [[1, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 1, 1, 1]],
                [[0, 0, 0, 1], [0, 1, 1, 1], [0, 0, 0, 1], [1, 1, 0, 0]],
                [[0, 0, 1, 1], [0, 1, 1, 0], [0, 0, 1, 1], [0, 1, 1, 1]]]) 
    maze = MazePlot(arr, (0, 0), (0, 3))
    maze.grid_init()
#    print(maze.maze_closed())
    maze.draw_walls()
#    maze.animate_drawing_walls()
    maze.show()
    
    maze_rect = MazePlot(arr_rect, (4, 1), (4, 3)) 
    maze_rect.grid_init()
#    print(maze.maze_closed())
    maze_rect.draw_walls()
#    maze.animate_drawing_walls()
    maze_rect.show()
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
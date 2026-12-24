
# -*- coding: utf-8 -*-
"""
Created on Mon Apr 20 18:45:05 2026
@author: Vagrant

#    N              0
#    |              |
# W --- E        3 --- 1
#    |              |
#    S              2

"""

import os
import re

#import cv2
#import moviepy.video.io.ImageSequenceClip

import numpy as np
import matplotlib.pyplot as plt
# import matplotlib.animation as animation
# from collections import deque

class MazePlotClass:
    def __init__(self, height: int, width: int, entry: tuple, exitm: tuple) -> None: #noqa maze_bitarr: npt.NDArray):
        self.height = height
        self.width = width
        self.entry = entry   # (row, column) = (height, width)
        self.exit = exitm    # (row, column) = (height, width)
#        self.maze = maze_bitarr

# Creates an empty maze with all walls closed
    def maze_closed(self):
        return np.ones((self.height, self.width, 4), dtype=int)

# Carve corridor: open wall between cell (y,x) and neighbour
    def open_wall(self, y, x, side):
    # sides: 
    # 0...North/top
    # 1...East/right
    # 2...South/bottom
    # 3...West/left
        m = self.maze_closed(self)
        m[y, x, side] = 0
        if side == 0 and y > 0:      # top -> neighbor bottom
            m[y - 1, x, 2] = 0
        if side == 2 and y < self.height - 1:    # bottom -> neighbor top
            m[y + 1, x, 0] = 0
        if side == 1 and x < self.width - 1:    # right -> neighbor left
            m[y, x + 1, 3] = 0
        if side == 3 and x > 0:      # left -> neighbor right
            m[y, x - 1, 1] = 0

    # Utility: neighbors of a cell given all_closed
    def neighbors(self, y, x, m):
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        for s, (dy, dx) in enumerate(directions):
            ny = y + dy
            nx = x + dx
            if 0 <= ny < self.height and 0 <= nx < self.width and m[y, x, s] == 0:
                yield (ny, nx)

# BFS to find shortest path;
# For animation: collect (in a list), the visited cells, in the order in which
# they are visited
def bfs_solve(m, start, end):
    height, width = m.shape[:2]
    q = deque([start])
    prev = {start: None}
    visited_in_order = [start]
    while q:
        current = q.popleft()
        if current == end:
            break
        for nb in neighbors(current[0], current[1], m):
            if nb not in prev:
                prev[nb] = current
                q.append(nb)
                visited_in_order.append(nb)
    # reconstruct path
    if end not in prev:
        return None, visited_in_order
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = prev[current]
    path.reverse()
    return path, visited_in_order

if __name__ == '__main__':
    height = 4
    width = 6
    entry = (0, 0)
    exitm = (3, 0)
    m = MazePlotClass(height, width, entry, exitm)
    all_closed = m.maze_closed()
    for y in range(height):
        for x in range(width):
            m.maze_closed[y, x, :] = 1
    # for x in range(W-1):
    #     open_wall(maze_closed, 0, x, 1)
    # open_wall(all_closed, 0, width - 1, 2)
    # open_wall(all_closed, 1, width - 1, 2)
    # open_wall(maze_closed, 2, width - 1, 3)
    # open_wall(maze_closed, 2, 2, 1)
    # open_wall(maze_closed, 2, 3, 1)
    # open_wall(maze_closed, 2, 4, 2)
    # open_wall(maze_closed, 3, 4, 3)
    
# path, visit_order = bfs_solve(maze_closed, entry, exit)

    # --- Plotting ---
    cell_size = 1.0
    fig, ax = plt.subplots(figsize=(width, height))
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect('equal')
    ax.axis('off')

    # Draw maze walls
    lines = []
    for y in range(height):
        for x in range(width):
            cx, cy = x, height - y - 1  # flip y so row 0 at top
            north = all_closed[y, x, 0]
            east = all_closed[y, x, 1]
            south = all_closed[y, x, 2]
            west = all_closed[y, x, 3]
            if north:
                lines.append(((cx, cy + 1), (cx + 1, cy + 1)))
            if east:
                lines.append(((cx + 1, cy + 1), (cx + 1, cy)))
            if south:
                lines.append(((cx + 1, cy), (cx, cy)))
            if west:
                lines.append(((cx, cy), (cx, cy + 1)))
    for a,b in lines:
        ax.plot([a[0], b[0]], [a[1], b[1]], color='black', linewidth=2)

# Mark entry and exit
    ex_c = (entry[1] + 0.5, H - entry[0] - 0.5)
    ey_c = (exit[1]  + 0.5, H - exit[0]  - 0.5)
    ax.scatter([ex_c[0]], [ex_c[1]], c='green', s=80, zorder=3, label='entry')
    ax.scatter([ey_c[0]], [ey_c[1]], c='red',   s=80, zorder=3, label='exit')
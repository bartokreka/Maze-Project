# -*- coding: utf-8 -*-
"""
Created on Fri Apr 24 16:32:12 2026

@author: Vagrant
"""

import numpy as np
import matplotlib.pyplot as plt
from collections import deque

class MazePlotClass:
    def __init__(self, height, width, entry, exit_pos):
        self.height = height
        self.width = width
        self.entry = entry
        self.exit = exit_pos
        self.maze = np.ones((height, width, 4), dtype=int)  # All walls closed initially
    
    def open_wall(self, y, x, side):
        """
        Open wall between cell (y,x) and neighbour.
        sides: 0=North, 1=East, 2=South, 3=West
        """
        self.maze[y, x, side] = 0
        
        if side == 0 and y > 0:                          # top -> neighbor bottom
            self.maze[y - 1, x, 2] = 0
        if side == 2 and y < self.height - 1:           # bottom -> neighbor top
            self.maze[y + 1, x, 0] = 0
        if side == 1 and x < self.width - 1:            # right -> neighbor left
            self.maze[y, x + 1, 3] = 0
        if side == 3 and x > 0:                         # left -> neighbor right
            self.maze[y, x - 1, 1] = 0
    
    def neighbors(self, y, x):
        """Yield neighbors of cell (y, x) where walls are open."""
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        for side, (dy, dx) in enumerate(directions):
            ny, nx = y + dy, x + dx
            if 0 <= ny < self.height and 0 <= nx < self.width and self.maze[y, x, side] == 0:
                yield (ny, nx)
    
    def bfs(self, start, end):
        """
        BFS to find shortest path.
        Returns: (path, visited_in_order)
        """
        q = deque([start])
        prev = {start: None}
        visited_in_order = [start]
        
        while q:
            current = q.popleft()
            if current == end:
                break
            for nb in self.neighbors(*current):
                if nb not in prev:
                    prev[nb] = current
                    q.append(nb)
                    visited_in_order.append(nb)
        
        # Reconstruct path
        if end not in prev:
            return None, visited_in_order
        
        path = []
        current = end
        while current is not None:
            path.append(current)
            current = prev[current]
        path.reverse()
        return path, visited_in_order
    
    def plot_maze(self):
        """Visualize the maze."""
        cell_size = 1.0
        fig, ax = plt.subplots(figsize=(self.width, self.height))
        ax.set_xlim(0, self.width)
        ax.set_ylim(0, self.height)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Draw maze walls
        lines = []
        for y in range(self.height):
            for x in range(self.width):
                cx, cy = x, self.height - y - 1  # flip y so row 0 at top
                north = self.maze[y, x, 0]
                east = self.maze[y, x, 1]
                south = self.maze[y, x, 2]
                west = self.maze[y, x, 3]
                
                if north:
                    lines.append(((cx, cy + 1), (cx + 1, cy + 1)))
                if east:
                    lines.append(((cx + 1, cy + 1), (cx + 1, cy)))
                if south:
                    lines.append(((cx + 1, cy), (cx, cy)))
                if west:
                    lines.append(((cx, cy), (cx, cy + 1)))
        
        for a, b in lines:
            ax.plot((a[0], b[0]), (a[1], b[1]), color='black', linewidth=4)
        
        # Entry and exit markers
        entry_c = (self.entry + 0.5, self.height - self.entry - 0.5)
        exit_c = (self.exit + 0.5, self.height - self.exit - 0.5)
        ax.scatter([entry_c], [entry_c], c='green', s=80, zorder=3, label='entry')
        ax.scatter([exit_c], [exit_c], c='red', s=80, zorder=3, label='exit')
        ax.legend()
        
        plt.show()


if __name__ == '__main__':
    height, width = 4, 6
    entry = (0, 0)
    exit_pos = (3, 0)
    
    m = MazePlotClass(height, width, entry, exit_pos)
    
    # Manually carve some corridors for testing
    for x in range(width - 1):
        m.open_wall(0, x, 1)  # Open east walls in top row
    m.open_wall(0, width - 1, 2)
    m.open_wall(1, width - 1, 2)
    m.open_wall(2, width - 1, 3)
    m.open_wall(2, 2, 1)
    m.open_wall(2, 3, 1)
    m.open_wall(2, 4, 2)
    m.open_wall(3, 4, 3)
    
    # Solve and plot
    # path, visit_order = m.bfs_solve(entry, exit_pos)
    # print(f"Path: {path}")
    # print(f"Visited order: {visit_order}")
    
    m.plot_maze()
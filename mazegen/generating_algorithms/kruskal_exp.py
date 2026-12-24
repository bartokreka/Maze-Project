#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue May  5 19:43:25 2026

@author: nklemenc
"""

import numpy as np
import numpy.typing as npt
import random
from typing import Dict, Any, Tuple, List, Set, Generator
import matplotlib.pyplot as plt

DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


# Assuming these are defined elsewhere as per your prompt
# from your_module import restricted, DIRECTIONS, MazeError, singletons, get_cell, get_neighbour

def kruskal(mazeobj: Dict[str, Any]) -> npt.NDArray:
    height = mazeobj["HEIGHT"]
    width = mazeobj["WIDTH"]
    seed = mazeobj.get("SEED", 42)
    random.seed(seed)

    # Initialize maze: 0 = wall, 1 = path (or specific bitmasks for directions)
    # Assuming shape (height, width, 4) where 4 represents 4 directions (N, E, S, W)
    # 0 = wall, 1 = open path in that direction
    maze = np.ones((height, width, 4), dtype=int)
    
    # Initialize Union-Find structure
    # parent maps (y, x) -> (parent_y, parent_x)
    parent: Dict[Tuple[int, int], Tuple[int, int]] = {}
    # rank maps (y, x) -> int (for union by rank)
    rank: Dict[Tuple[int, int], int] = {}
    
    # Initialize all cells as their own parent
    for y in range(height):
        for x in range(width):
            # Skip restricted area if needed, but usually we process all and check later
            # Or we can initialize only valid cells
            parent[(y, x)] = (y, x)
            rank[(y, x)] = 0

    def find(cell: Tuple[int, int]) -> Tuple[int, int]:
        if parent[cell] != cell:
            parent[cell] = find(parent[cell]) # Path compression
        return parent[cell]

    def union(cell1: Tuple[int, int], cell2: Tuple[int, int]):
        root1 = find(cell1)
        root2 = find(cell2)
        
        if root1 != root2:
            # Union by rank
            if rank[root1] < rank[root2]:
                parent[root1] = root2
            elif rank[root1] > rank[root2]:
                parent[root2] = root1
            else:
                parent[root2] = root1
                rank[root1] += 1
            return True
        return False

    # Get all possible walls (edges between adjacent cells)
    # We represent a wall by the pair of cells it separates
    edges: List[Tuple[Tuple[int, int], Tuple[int, int], int]] = []
    
    restricted_logo = restricted(height, width)

    for y in range(height):
        for x in range(width):
            if (y, x) in restricted_logo:
                continue
            
            # Check Right (East) neighbor
            if x + 1 < width and (y, x + 1) not in restricted_logo:
                edges.append(((y, x), (y, x + 1), 2)) # 2 = East direction
            # Check Down (South) neighbor
            if y + 1 < height and (y + 1, x) not in restricted_logo:
                edges.append(((y, x), (y + 1, x), 1)) # 1 = South direction

    # Shuffle edges randomly
    random.shuffle(edges)

    # Process edges
    for cell1, cell2, direction in edges:
        if union(cell1, cell2):
            # Remove wall between cell1 and cell2
            # Set bit for direction in cell1
            maze[cell1, cell1, direction] = 0
            # Set opposite bit in cell2
            opposite_dir = (direction + 2) % 4
            maze[cell2, cell2, opposite_dir] = 0

    # Ensure start and end points are open if needed
    # start = get_start(maze) # Placeholder if you have a specific start logic
    
    return maze

def singletons(height: int, width: int) -> Dict[Tuple[int, int], int]:
    # Note: The original function returned a dict mapping cell to ID.
    # In Kruskal's, we usually use Union-Find (parent array) instead of a simple ID map.
    # If you strictly need this function for another purpose, here is the fixed syntax:
    logo = restricted(height, width) 
    singletons = {(y, x): n for n, (y, x) in enumerate((y, x) 
                for y in range(height) for x in range(width))}
    for item in singletons:
        if item in logo:
            singletons[item] = -42
    return singletons

def get_cell(mazeobj: Dict[str, Any]) -> Tuple[int, int]:
    """
    Random starting cell; avoids the restricted area
    """
    height = mazeobj["HEIGHT"] # Fixed missing '='
    width = mazeobj["WIDTH"]
    seed = mazeobj.get("SEED", 42)
    random.seed(seed)
    restricted_logo = restricted(height, width)
    max_attempts = 100
    for _ in range(max_attempts):
        cell_y = random.randint(0, height - 1)
        cell_x = random.randint(0, width - 1)
        if (cell_y, cell_x) not in restricted_logo:
            return (cell_y, cell_x)
    for y in range(height):
        for x in range(width):
            if (y, x) not in restricted_logo:
                return (y, x)
    raise MazeError("Could not find a valid starting point.")


def get_neighbour(y: int, x: int, maze: npt.NDArray, connected: Dict) -> Generator:
    # Note: 'connected_to' was undefined in your snippet, assuming 'connected' is the intended arg
    # or we use the Union-Find logic directly.
    height, width, _ = maze.shape
    restricted_logo = restricted(height, width)
    directions = list(enumerate(DIRECTIONS)) 
    for s, (dy, dx) in directions:
        new_y, new_x = y + dy, x + dx
        if not (0 <= new_y < height and 0 <= new_x < width):
            continue
        if (new_y, new_x) in restricted_logo:
            continue

        if (y, x) in connected and (new_y, new_x) in connected[(y, x)]:
            continue
            
        yield (new_y, new_x, s) # Yield neighbor and direction index
        

def restricted(height: int, width: int) -> npt.NDArray:
    if height < 5 or width < 7:
        return {}
    if height % 2 == 1:
        y = (height - 5) // 2
    else:
        y = ((height - 5) // 2) - 1
    if width % 2 == 1:
        x = (width - 7) // 2
    else:
        x = ((width - 7) // 2) - 1
    restricted_logo = [(y - 1, y), (y, y + 1), (y + 3, y + 4), (y + 4, y + 5), (y + 5, y + 6), (y + 6, y + 7), 
                  (y, x), (y + 1, x + 6),
                  (y + 2, x), (y + 2, x + 1), (y + 2, x + 2), (y + 2, x + 4), (y + 2, x + 5), (y + 2, x + 6),  # noqa
                  (y + 3, x + 2), (y + 3, x + 4),
                  (y + 4, x + 2), (y + 4, x + 4), (y + 4, x + 5), (y + 4, x + 6)] # noqa
    return restricted_logo


def maze_main() -> None:
    mazeobj = {
        "HEIGHT": 12,
        "WIDTH": 12,
        "ENTRY": (0, 0),
        "EXIT": (0, 11),
        "SEED": 0,
        "PERFECT": False
    }
    height = mazeobj["HEIGHT"]
    width = mazeobj["WIDTH"]
    entry = mazeobj["ENTRY"]
    exitm = mazeobj["EXIT"]

    maze = kruskal(mazeobj)

    plt.clf()
    fig, ax = plt.subplots(figsize=(width, height))

    ax.clear()
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect('equal')
    ax.invert_yaxis()
    ax.axis('off')

    # cell_size = 1.0
    lines = []
    for y in range(height):
        for x in range(width):
            north = maze[y, x, 0]
            east = maze[y, x, 1]
            south = maze[y, x, 2]
            west = maze[y, x, 3]
            if north:
                lines.append(((x, y), (x + 1, y)))
            if east:
                lines.append(((x + 1, y), (x + 1, y + 1)))
            if south:
                lines.append(((x, y + 1), (x + 1, y + 1)))
            if west:
                lines.append(((x, y), (x, y + 1)))
    for cx, cy in lines:
        ax.plot((cx[0], cy[0]), (cx[1], cy[1]), color='black', linewidth=6)

#   Entry and exit
    entrypoint = (entry[1] + 0.5, entry[0] + 0.5)
    exitpoint = (exitm[1] + 0.5, exitm[0] + 0.5)
    ax.scatter(entrypoint[0], entrypoint[1], color='lightgreen', marker="*",
               s=1200, zorder=3)
    ax.scatter(exitpoint[0], exitpoint[1], color='magenta', marker="o", s=1200,
               zorder=3)

    plt.tight_layout()
    plt.show()
    ax.clear()
    fig.clear()
    plt.clf()



if __name__ == '__main__':
    maze_main()

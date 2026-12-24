#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon May  4 14:38:45 2026

@author: nklemenc
"""


import numpy as np
import numpy.typing as npt
import random
from typing import Tuple, List, Dict, Any

from .dfs import restricted, remove_some_more_walls

# (side, dy, dx): looking only east and south lists every inner wall once
EAST_AND_SOUTH = [(1, 0, 1), (2, 1, 0)]
# SIDES = [0, 1, 2, 3] # [N, E, S, W]

Cell = Tuple[int, int]


def kruskal(mazeobj: Dict[str, Any]) -> npt.NDArray:
    """
    KRUSKAL'S ALGORITHM
    At first every cell is a singleton, that is, a group of its own. The walls
    between the cells are visited in a random order; if the cells on the two
    sides of a wall belong to different groups, the wall is opened and the
    groups are joined. If they are already in the same group, the wall stays,
    because opening it would make a loop.
    Arguments:
        MAZEOBJ, a dictionary with the values from the config file
    Returns:
        MAZE is a (height, width, 4) NumPy array
    """
    height = mazeobj["HEIGHT"]
    width = mazeobj["WIDTH"]
    random.seed(mazeobj["SEED"])
    maze = np.ones((height, width, 4), dtype=int)
    parent = singletons(height, width)
    walls = get_walls(parent)
    random.shuffle(walls)
    for (y, x), side, (new_y, new_x) in walls:
        group = find_group((y, x), parent)
        new_group = find_group((new_y, new_x), parent)
        if group != new_group:
            maze[y, x, side] = 0  # Remove current cell's wall
            maze[new_y, new_x, (side + 2) % 4] = 0  # Remove neighbouring wall
            parent[new_group] = group
    if mazeobj["PERFECT"] is False:
        remove_some_more_walls(maze)
    return maze


def singletons(height: int, width: int) -> Dict[Cell, Cell]:
    """
    Every cell outside the logo is its own parent, i.e. a group of one cell
    """
    logo = set(restricted(height, width)[0])
    return {(y, x): (y, x) for y in range(height) for x in range(width)
            if (y, x) not in logo}


def get_walls(cells: Dict[Cell, Cell]) -> List[Tuple[Cell, int, Cell]]:
    """
    All walls between two neighbouring cells, as (cell, side, neighbour);
    the logo is not among the cells, so its walls are never listed
    """
    walls = []
    for y, x in cells:
        for side, dy, dx in EAST_AND_SOUTH:
            if (y + dy, x + dx) in cells:
                walls.append(((y, x), side, (y + dy, x + dx)))
    return walls


def find_group(cell: Cell, parent: Dict[Cell, Cell]) -> Cell:
    """
    Follow the parents up to the cell which represents the whole group
    """
    while parent[cell] != cell:
        parent[cell] = parent[parent[cell]]  # shorten the way for next time
        cell = parent[cell]
    return cell

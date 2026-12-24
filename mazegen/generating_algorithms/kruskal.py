#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon May  4 14:38:45 2026

@author: nklemenc
"""


import numpy as np
import numpy.typing as npt
import random
from collections import deque
from collections.abc import Iterator
import matplotlib.pyplot as plt
from typing import Tuple, List, Dict, Any, Generator
# from configparser import ConfigParser
# from ..mazeerrorclass import MazeError

# move north, east, south, westw
DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
# SIDES = [0, 1, 2, 3] # [N, E, S, W]

def kruskal(mazeobj: dict) -> npt.NDArray:
    """
    An algorithm for generating a perfect maze.
    pseudocode: while singletons[value] >= 0:
    
    Arguments:
        mazeobj, a Dict with the values from the config file
    Returns:
        a (height, width, 4) NumPy array
    """
    height = mazeobj["HEIGHT"]
    width = mazeobj["WIDTH"]
    maze = np.ones((height, width, 4), dtype=int)
    singletons_dict = singletons(height, width)
    connected_to = {}
    while singletons:
        y, x = get_cell(mazeobj)
        new_y, new_x = get_neighbour(y, x, maze, connected_to)
        ...


    #start = get_start(maze)

def singletons(height: int, width: int) -> Any:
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
    height = mazeobj["HEIGHT"]
    width = mazeobj["WIDTH"]
    seed = mazeobj["SEED"]  # config.get_seed()
    random.seed(seed)
    restricted_logo, _ = restricted(height, width)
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
#    raise MazeError("Could not find a valid starting point.")
    raise ValueError("Could not find a valid starting point.")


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


def get_neighbour(y: int, x: int, maze: npt.NDArray, connected: dict) -> Generator:  # noqa
    height, width, _ = maze.shape
    restricted_logo = restricted(height, width)
    directions = list(enumerate(DIRECTIONS.copy()))
    for s, (dy, dx) in directions:
        new_y, new_x = y + dy, x + dx
        if not (0 <= new_y < height and 0 <= new_x < width):
            continue
        if (new_y, new_x) in restricted_logo:
            continue
        if (new_y, new_x) in connected_to[(y, x)]:
            continue
        yield (new_y, new_x)
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import numpy.typing as npt
from typing import Tuple

# direction: (dy, dx)
MOVES = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}


def draw_maze(maze: npt.NDArray, entry: Tuple[int, int],
              exitm: Tuple[int, int], path: str = "") -> str:
    """
    Draw the maze with plain characters, to be printed in the terminal
    Arguments:
        MAZE: a (height, width, 4) NumPy array, walls in the order N, E, S, W
        ENTRY, EXITM: cells as (row, column), marked with IN and EX
        PATH: directions from ENTRY, such as "NEES", marked with dots;
              leave it empty to hide the solution
    Returns:
        the drawing as one string; closed cells (the 42 logo) are ##
    """
    height, width, _ = maze.shape
    marks = {}
    y, x = entry
    for step in path:
        dy, dx = MOVES[step]
        y, x = y + dy, x + dx
        marks[(y, x)] = ".."
    marks[entry] = "IN"
    marks[exitm] = "EX"

    rows = []
    for y in range(height):
        top = "+"
        middle = "|" if maze[y, 0, 3] else " "
        for x in range(width):
            north, east, _, _ = maze[y, x]
            inside = "##" if maze[y, x].all() else "  "
            top += ("--" if north else "  ") + "+"
            middle += marks.get((y, x), inside) + ("|" if east else " ")
        rows += [top, middle]
    rows.append("+" + "".join(("--" if maze[height - 1, x, 2] else "  ") + "+"
                              for x in range(width)))
    return "\n".join(rows)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import numpy as np
import numpy.typing as npt
from collections import deque
from collections.abc import Iterator
import matplotlib.pyplot as plt


def neighbours(y, x, maze: npt.NDArray) -> tuple:
    height, width, _ = maze.shape
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    for s, (dy, dx) in enumerate(directions):
        new_y, new_x = y + dy, x + dx
        if 0 <= new_y < height and 0 <= new_x < width and maze[y, x, s] == 0:
            yield (new_y, new_x)


def bfs(maze: np.ndarray, entry: tuple, exitm: tuple):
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
    height, width, _ = maze.shape
    q = deque([entry])
    prev = {entry: None}
    visited_in_order = [entry]
    while q:
        current = q.popleft()
        if current == exitm:
            break
        for nb in neighbours(current[0], current[1], maze):
            if nb not in prev:
                prev[nb] = current
                q.append(nb)
                visited_in_order.append(nb)
    if exitm not in prev:
        return None, visited_in_order
    path = []
    current = exitm
    while current is not None:
        path.append(current)
        current = prev[current]
    path.reverse()
    return path, visited_in_order


def convert_directions_to_string(list_of_pairs: list) -> str:
    path = str()
    i = 1
    while i < len(list_of_pairs):
        smer = (list_of_pairs[i][0] - list_of_pairs[i - 1][0],
                list_of_pairs[i][1] - list_of_pairs[i - 1][1])
        print(smer)
        if smer == (-1, 0):
            path += "N"
        elif smer == (1, 0):
            path += "S"
        elif smer == (0, 1):
            path += "E"
        elif smer == (0, -1):
            path += "W"
        i += 1
    return path


def fmain():
    arr_rect = np.array([
        [[1, 0, 0, 1], [1, 0, 0, 0], [1, 0, 1, 0], [1, 0, 0, 0], [1, 1, 0, 0]], 
        [[0, 1, 1, 1], [0, 1, 0, 0], [1, 0, 0, 1], [0, 1, 0, 0], [1, 1, 0, 1]],
        [[1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 1], [0, 1, 0, 0]],
        [[0, 0, 0, 1], [0, 1, 1, 1], [0, 0, 0, 1], [1, 0, 0, 0], [1, 1, 0, 0]],
        [[0, 0, 0, 1], [0, 1, 0, 0], [0, 0, 1, 1], [0, 1, 0, 1], [0, 1, 0, 1]],
        [[0, 1, 1, 1], [0, 1, 0, 1], [1, 1, 0, 1], [0, 1, 1, 1], [0, 1, 0, 1]],
        [[0, 0, 1, 1], [0, 1, 1, 0], [0, 0, 1, 1], [1, 0, 1, 0], [0, 1, 1, 0]]
        ]) 
    height, width, _ = arr_rect.shape
    entry_rect = (5, 2)
    exitm_rect = (6, 0)

#    plt.figure()
    fig, ax = plt.subplots(figsize=(width, height))
    fig.set_facecolor('lightgreen')
    ax.clear()
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect('equal')
    ax.invert_yaxis()
    ax.axis('off')

    cell_size = 1.0
    lines = []
    for y in range(height):
        for x in range(width):
            north = arr_rect[y, x, 0]
            east = arr_rect[y, x, 1]
            south = arr_rect[y, x, 2]
            west = arr_rect[y, x, 3]
            if north:
                lines.append(((x, y), (x + 1, y)))
            if east:
                lines.append(((x + 1, y), (x + 1, y + 1)))
            if south:
                lines.append(((x, y + 1), (x + 1, y + 1)))
            if west:
                lines.append(((x, y), (x, y + 1)))
    for cx, cy in lines:
        ax.plot((cx[0], cy[0]), (cx[1], cy[1]), color='black', linewidth=4)

    # Mark entry and exit
    entrypoint = (entry_rect[1] + 0.5, entry_rect[0] + 0.5)
    exitpoint = (exitm_rect[1] + 0.5, exitm_rect[0] + 0.5)
    ax.scatter(entrypoint[0], entrypoint[1], color='green', s=100, zorder=3,
               label='entry')
    ax.scatter(exitpoint[0], exitpoint[1], color='magenta', s=100, zorder=3,
               label='exit')

#   Calculate, list and draw visited cells and the path
    path_rect, order_rect = bfs(arr_rect, entry_rect, exitm_rect)
    # print(f'\033[0;96mPATH:\033[0;0m\n{path_rect}')
    # print(f'\033[0;96mORDER:\033[0;0m\n{order_rect}')
    visited_x = []
    visited_y = []
    for x, y in order_rect:
        visited_x.append(x + 0.5)
        visited_y.append(y + 0.5)
    ax.scatter(visited_y, visited_x, c='skyblue', s=80, zorder=2, alpha=0.6)
    path_x = []
    path_y = []
    for x, y in path_rect:
        path_x.append(x + 0.5)
        path_y.append(y + 0.5)
#    ax.scatter(path_y, path_x, c='skyblue', s=40, zorder=3)
    ax.plot(path_y, path_x, color='violet', linewidth=3, zorder=4)
    plt.show()


if __name__ == '__main__':
    fmain()

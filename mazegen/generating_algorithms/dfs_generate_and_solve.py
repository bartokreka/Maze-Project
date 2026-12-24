#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import numpy as np  # type: ignore
import numpy.typing as npt  # type: ignore
import random
import matplotlib.pyplot as plt  # type: ignore
from typing import Tuple, List, Dict


# move north, east, south, west
DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
# SIDES = [0, 1, 2, 3] # [N, E, S, W]


def dfs_generate_and_solve(mazeobj: Dict) -> Tuple[npt.NDArray,
                                                   List[Tuple[int, int]]]:
    """
    DEPTH-FIRST ALGORITHM
    The starting point is the ENTRY and is therefore not random, but to
    regenerate the maze, seeding is still required. As with the rDFS,
    the algorithm carves corridors until it reaches the EXIT
    AND
    all cells have been visited.
    Arguments:
        MAZEOBJ is a maze object of the type ConfigParser, basically
        a dictionary with the parameters given in the config file
    Returns:
        MAZE is a (height, width, 4) NumPy array and PATH is a list of ordered
        pairs
    """
    height = mazeobj["HEIGHT"]
    width = mazeobj["WIDTH"]
    entry = mazeobj["ENTRY"]
    exitm = mazeobj["EXIT"]
    seed = mazeobj["SEED"]
    maze = np.ones([height, width, 4])
    restricted_logo = set(restricted(height, width)[0])
    start = entry
    stack = [start]
    visited = np.zeros((height, width), dtype=bool)
    prev = {entry: None}  # Dict[Tuple[int, int], Optional[Tuple[int, int]]]
    visited[start] = True
    random.seed(seed)
    while stack:
        current_y, current_x = stack[-1]
        nb = neighbours(current_y, current_x, mazeobj, restricted_logo, visited)  # noqa
        if nb:
            side, new_y, new_x = random.choice(nb)
            maze[current_y, current_x, side] = 0  # Remove wall
            neighbour_wall = (side + 2) % 4
            maze[new_y, new_x, neighbour_wall] = 0  # Remove neighbouring wall  # noqa
            visited[new_y, new_x] = True
            prev[(new_y, new_x)] = (current_y, current_x)  # breadcrums for the path  # noqa
            stack.append((new_y, new_x))
        else:
            stack.pop()
    if mazeobj["PERFECT"] is False:
        remove_some_more_walls(maze)
        return maze, []
    path = []  # List[Tuple(int, int)]
    current = exitm
    while current is not None:
        path.append(current)
        current = prev.get(current)
    path.reverse()
    return maze, path


def restricted(height: int, width: int) -> Tuple[List[Tuple[int, int]],
                                                 List[Tuple[int, int]]]:
    if height < 7 or width < 9:
        return [], []
    if height % 2 == 1:
        y = (height - 5) // 2 + 1
    else:
        y = ((height - 5) // 2)
    if width % 2 == 1:
        x = (width - 7) // 2 + 1
    else:
        x = ((width - 7) // 2)
    restricted = [(y, x), (y, x + 4), (y, x + 5), (y, x + 6),
                  (y + 1, x), (y + 1, x + 6),
                  (y + 2, x), (y + 2, x + 1), (y + 2, x + 2), (y + 2, x + 4),
                  (y + 2, x + 5), (y + 2, x + 6),
                  (y + 3, x + 2), (y + 3, x + 4),
                  (y + 4, x + 2), (y + 4, x + 4), (y + 4, x + 5), (y + 4, x + 6)] # noqa
    restricted_open = [(y, x + 1), (y, x + 2), (y, x + 3),
                  (y + 1, x + 1), (y + 1, x + 2), (y + 1, x + 3), (y + 1, x + 4), # noqa
                  (y + 1, x + 5),
                  (y + 2, x + 3),
                  (y + 3, x), (y + 3, x + 1), (y + 3, x + 3), (y + 3, x + 5),
                  (y + 3, x + 6),
                  (y + 4, x), (y + 4, x + 1), (y + 4, x + 3)] # noqa 
    return restricted, restricted_open


def neighbours(y: int, x: int, mazeobj: Dict, restricted_logo: set,
               visited: npt.NDArray) -> List:
    height = mazeobj["HEIGHT"]
    width = mazeobj["WIDTH"]
    exitm = mazeobj["EXIT"]
    neighbours = []
    directions = list(enumerate(DIRECTIONS.copy()))
    random.shuffle(directions)
    for s, (dy, dx) in directions:
        new_y, new_x = y + dy, x + dx
        if not (0 <= new_y < height and 0 <= new_x < width):
            continue
        if restricted_logo is []:
            continue
        if (new_y, new_x) in restricted_logo:
            continue
        if visited[new_y, new_x] and not (new_y, new_x) is exitm:
            continue
        neighbours.append((s, new_y, new_x))
    return neighbours


def remove_some_more_walls(maze: npt.NDArray) -> npt.NDArray:
    height, width, _ = maze.shape
    if height > 7 and width > 9:
        if height % 2 == 1:
            ry = (height - 5) // 2 + 1
        else:
            ry = ((height - 5) // 2)
        if width % 2 == 1:
            rx = (width - 7) // 2 + 1
        else:
            rx = ((width - 7) // 2)
        restricted = [(y, x) for y in range(ry, ry + 7)  for x in range(rx, rx + 9)]  # noqa
        cells = [(y, x) for y in range(1, height - 1) for x in range(1, width - 1)  # noqa
                 if (y, x) not in restricted]
    else:
        cells = [(y, x) for y in range(1, height - 1) for x in range(1, width - 1)]  # noqa
    if cells:
        n = int(0.22 * len(cells))
        directions = list(enumerate(DIRECTIONS.copy()))
        random.shuffle(cells)
        while n > 0:
            current_y, current_x = random.choice(cells)
            side, direction = random.choice(directions)
            maze[current_y, current_x, side] = 0  # Remove current cell's wall
            new_y = current_y + direction[0]
            new_x = current_x + direction[1]
            neighbour_wall = (side + 2) % 4
            maze[new_y, new_x, neighbour_wall] = 0  # Remove neighbouring wall
            cells.remove((current_y, current_x))
            n -= 1
    return (maze)


def dfs_gen_and_solve_main() -> None:
    mazeobj = {
        "HEIGHT": 12,
        "WIDTH": 12,
        "ENTRY": (0, 0),
        "EXIT": (11, 11),
        "SEED": 0,
        "PERFECT": True
    }
    height = mazeobj["HEIGHT"]
    width = mazeobj["WIDTH"]
    entry = mazeobj["ENTRY"]
    exitm = mazeobj["EXIT"]

    COLOR = (0.4, 0.12, 0.553)
    COLOR_LOGO = (0.01, 0.72, 0.1)
    COLOR_OPEN = (0.8, 0.23, 0.53)
    color_arr = np.full((height, width, 3), COLOR, dtype=float)

    restricted_logo = restricted(height, width)[0]
    restricted_open = restricted(height, width)[1]
    for r in restricted_logo:
        color_arr[r[0], r[1]] = COLOR_LOGO
    for r in restricted_open:
        color_arr[r[0], r[1]] = COLOR_OPEN

    maze, path = dfs_generate_and_solve(mazeobj)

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

#   Path
    path_x = []
    path_y = []
    for point in path:
        path_x.append(point[0] + 0.5)
        path_y.append(point[1] + 0.5)
    ax.plot(path_y, path_x, color='darkorange', linewidth=12, zorder=2)
    plt.tight_layout()
    ax.imshow(color_arr, extent=[0, width, height, 0], aspect='auto')
    ax.imshow(maze, extent=[0, width, height, 0], aspect='auto')
    plt.show()
    ax.clear()
    fig.clear()
    plt.clf()


if __name__ == '__main__':
    dfs_gen_and_solve_main()

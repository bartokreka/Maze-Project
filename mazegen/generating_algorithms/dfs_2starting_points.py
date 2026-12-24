#!/usr/bin/env python3
# -*- coding: utf-8 -*-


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


def dfs(mazeobj: Dict) -> npt.NDArray:
    """
    DEPTH-FIRST ALGORITHM
    The starting point is a randomly selected cell (a, b) (error checking: that
    a is within [0, height) and
    b is wihin [0, width));
    a list of directions is shuffled anf one tries to move into the next cell;
    if it is within thebounds of the grid and it has not yet been visited, the
    wall is opened and one moves into the next cell,
    untill all cells have ben visited
    SEEDING to get the starting cell randomly:
        - uses the provided SEED if there is one;
        - used default SEED=0 if there is none provided
    Arguments:
        MAZEOBJ is a maze object of the type ConfigParser, basically
        a dictionary with the parameters given in the config file
    Returns:
        MAZE is a (height, width, 4) NumPy array
    """
    height = mazeobj["HEIGHT"]
    width = mazeobj["WIDTH"]
    maze = np.ones([height, width, 4])  # i.e., all_closed = np.ones([h, w, 4])
    restricted_logo = set(restricted(height, width)[0])
    # restricted_open = restricted(height, width)[1]
    try:
        start1 = get_start(mazeobj)
        start2 = get_start(mazeobj)
    except ValueError as verr:
        print(verr)
        exit()
    # except MazeError as mzerr:
    #     print(mzerr)
    #     exit()
    visited = np.zeros((height, width), dtype=bool)
    stack = [start1, start2]
    visited[start1] = True
    visited[start2] = True
    while stack:
        current_y1, current_x1 = stack[-2]
        current_y2, current_x2 = stack[-1]                
        nb1 = neighbours(current_y1, current_x1, maze, restricted_logo, visited)
        nb2 = neighbours(current_y2, current_x2, maze, restricted_logo, visited)
        if nb1:
            side1, new_y1, new_x1 = random.choice(nb1)
            maze[current_y1, current_x1, side1] = 0  # Remove wall
            neighbour_wall_1 = (side1 + 2) % 4
            maze[new_y1, new_x1, neighbour_wall_1] = 0  # Remove neighbouring wall
            visited[new_y1, new_x1] = True
            stack.append((new_y1, new_x1))
        else:
            stack.pop(-2)
        if nb2:
            side2, new_y2, new_x2 = random.choice(nb2)
            maze[current_y2, current_x2, side2] = 0  # Remove wall
            neighbour_wall_2 = (side2 + 2) % 4
            maze[new_y2, new_x2, neighbour_wall_2] = 0  # Remove neighbouring wall
            visited[new_y2, new_x2] = True
            stack.append((new_y2, new_x2))
        else:
            stack.pop(-1)
    return maze


def get_start(mazeobj: Dict[str, Any]) -> Tuple[int, int]:
    """
    Random starting cell; avoids the restricted area
    """
    height, width = mazeobj["HEIGHT"], mazeobj["WIDTH"]
    seed = mazeobj["SEED"]  # config.get_seed()
    random.seed(seed)
    restricted_logo, _ = restricted(height, width)
    max_attempts = 100
    for _ in range(max_attempts):
        start_y = random.randint(0, height - 1)
        start_x = random.randint(0, width - 1)
        if (start_y, start_x) not in restricted_logo:
            return (start_y, start_x)
    for y in range(height):
        for x in range(width):
            if (y, x) not in restricted_logo:
                return (y, x)
#    raise MazeError("Could not find a valid starting point.")
    raise ValueError("Could not find a valid starting point.")


def restricted(height: int, width: int) -> Tuple[List[Tuple[int, int]],
                                                 List[Tuple[int, int]]]:
    if height < 5 or width < 7:
        return [], []
    if height % 2 == 1:
        y = (height - 5) // 2
    else:
        y = ((height - 5) // 2) - 1
    if width % 2 == 1:
        x = (width - 7) // 2
    else:
        x = ((width - 7) // 2) - 1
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


def neighbours(y: int, x: int, maze: npt.NDArray, restricted: list,
               visited: np.ndarray) -> List:
    height, width, _ = maze.shape
    neighbours = []
    directions = list(enumerate(DIRECTIONS.copy()))
    random.shuffle(directions)
    for s, (dy, dx) in directions:
        new_y, new_x = y + dy, x + dx
        if not (0 <= new_y < height and 0 <= new_x < width):
            continue
        if (new_y, new_x) in restricted:
            continue
        if visited[new_y, new_x]:
            continue
        neighbours.append((s, new_y, new_x))
    return neighbours


def neighbours_bfs(y, x, maze: npt.NDArray) -> Generator:
    height, width, _ = maze.shape
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    for s, (dy, dx) in enumerate(directions):
        new_y, new_x = y + dy, x + dx
        if 0 <= new_y < height and 0 <= new_x < width and maze[y, x, s] == 0:
            yield (new_y, new_x)


def bfs(maze: npt.NDArray, entry: tuple, exitm: tuple) -> Tuple[List[Tuple[int, int]],  # noqa
                                                                List[Tuple[int, int]]]:  # noqa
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
        for nb in neighbours_bfs(current[0], current[1], maze):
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


def dfs_maze_main() -> None:
    mazeobj = {
        "HEIGHT": 12,
        "WIDTH": 8,
        "ENTRY": (0, 0),
        "EXIT": (4, 4),
        "SEED": 0
    }
    height = mazeobj["HEIGHT"]
    width = mazeobj["WIDTH"]
    entry = mazeobj["ENTRY"]
    exitm = mazeobj["EXIT"]

    maze = dfs(mazeobj)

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
    # path, _ = bfs(maze, entry, exitm)
    # path_x = []
    # path_y = []
    # for point in path:
    #     path_x.append(point[0] + 0.5)
    #     path_y.append(point[1] + 0.5)
    # ax.plot(path_y, path_x, color='orange', linewidth=12, zorder=2)
    plt.tight_layout()
    plt.show()
    ax.clear()
    fig.clear()
    plt.clf()


def main_solved() -> None:
    mazeobj = {
        "HEIGHT": 12,
        "WIDTH": 8,
        "ENTRY": (0, 0),
        "EXIT": (4, 4),
        "SEED": 0
    }
    height = mazeobj["HEIGHT"]
    width = mazeobj["WIDTH"]
    entry = mazeobj["ENTRY"]
    exitm = mazeobj["EXIT"]

    COLOR = (0.4, 0.12, 0.553)
    COLOR_LOGO = (0.01, 0.72, 0.1)
    COLOR_OPEN = (0.8, 0.23, 0.53)
    color_arr = np.full((height, width, 3), COLOR, dtype=float)

    maze = dfs(mazeobj)
    path, _ = bfs(maze, entry, exitm)

    plt.clf()
    fig, ax = plt.subplots(figsize=(width, height))
    ax.clear()
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect('equal')
    ax.invert_yaxis()
    ax.axis('off')

    restricted_logo = restricted(height, width)[0]
    restricted_open = restricted(height, width)[1]
    for r in restricted_logo:
        color_arr[r[0], r[1]] = COLOR_LOGO
    for r in restricted_open:
        color_arr[r[0], r[1]] = COLOR_OPEN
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
        ax.plot((cx[0], cy[0]), (cx[1], cy[1]), color='black', linewidth=10)

#   Entry and exit
    entrypoint = (entry[1] + 0.5, entry[0] + 0.5)
    exitpoint = (exitm[1] + 0.5, exitm[0] + 0.5)
    ax.scatter(entrypoint[0], entrypoint[1], color='lightgreen', marker="*",
               s=1200, zorder=3)
    ax.scatter(exitpoint[0], exitpoint[1], color='magenta', marker="o", s=1000,
               zorder=3)

#   Path
    path_x = []
    path_y = []
    for point in path:
        path_x.append(point[0] + 0.5)
        path_y.append(point[1] + 0.5)
    ax.plot(path_y, path_x, color='yellow', linewidth=12, zorder=4)
    plt.tight_layout()
    ax.imshow(color_arr, extent=[0, width, height, 0], aspect='auto')
    ax.imshow(maze, extent=[0, width, height, 0], aspect='auto')
    plt.show()
    ax.clear()
    fig.clear()
    plt.clf()


if __name__ == '__main__':
     dfs_maze_main()
     main_solved()


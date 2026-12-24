
#
def hand_on_wall_solver(maze, start, finish):
    x, y = start
    fx, fy = finish

    direction = 2  # start facing East (good default)
    path = ""

    dx = [0, 1, 0, -1]   # W, S, E, N
    dy = [-1, 0, 1, 0]

    move_label = ["W", "S", "E", "N"]

    visited = set()  # debug safety

    while (x, y) != (fx, fy):
        state = (x, y, direction)
        if state in visited:
            print("Loop detected")
            break
        visited.add(state)

        right = (direction + 1) % 4
        left  = (direction - 1) % 4
        back  = (direction + 2) % 4

        if maze[x, y][right] == 0:
            direction = right
            x += dx[direction]
            y += dy[direction]
            path += move_label[direction]

        elif maze[x, y][direction] == 0:
            x += dx[direction]
            y += dy[direction]
            path += move_label[direction]

        elif maze[x, y][left] == 0:
            direction = left
            x += dx[direction]
            y += dy[direction]
            path += move_label[direction]

        else:
            direction = back

    print(path)
    return path
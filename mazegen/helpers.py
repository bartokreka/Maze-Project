
def visualize_example(inputfile, outputfile):
    with open(inputfile, 'r', encoding='utf-8') as file:
        content = file.read()
        with open(outputfile, 'w') as o_file:
            for char in content:
                if char == '\n':
                    o_file.write("\n")
                    continue
                value = format(int(char, 16), "04b")
                o_file.write(str(value))
    return outputfile

# def create_example_maze(file) -> npt.NDArray[np.int_]: 
#     h, w = get_example_dimentions(file) 
#     maze = np.zeros((h, w), dtype=object) 
#     with open(file, "r", encoding="utf-8") as file:
#         for i, line in enumerate(file): 
#             line = line.strip() 
#             for j, char in enumerate(line): 
#                 value = format(int(char, 16), "04b") 
#                 np_value = np.array(list(value)) 
#                 maze[i, j] = np_value 
#                 print(f"Maze dimentions = height: {h}, width: {w}") 
#                 hand_on_wall_solver(maze, (1, 1), (19,14)) 
#                 # print(maze[h - 1][w -1][2]) 
#     print(maze) 
#     return maze

# import sys
# from typing import Any
# from mazegen import Maze
# from mazegen.helpers import visualize_example


# def create_config_file(filepath: str) -> None:
#     try:
#         from mazegen import ConfigClass
#         config = ConfigClass()
#         config.set_defaults()
#         config.set_parameters(filepath, 
#                               HEIGHT=12, 
#                               WIDTH=12, 
#                               ENTRY=(0, 3), 
#                               EXIT=(11, 11))
#         config.select_algorithm()
#     except ImportError:
#         pass

# def create_config_object(filename: str) -> tuple[bool, dict[str, str]]:
#     maze_config = dict()
#     status = False
#     obj_keys = ["WIDTH", 
#                 "HEIGHT", 
#                 "ENTRY", 
#                 "EXIT", 
#                 "PERFECT", 
#                 "SEED",
#                 "ALGORITHM",
#                 "ANIMATE",
#                 "OUTPUT_FILE"]
#     try:
#         file = open(filename, "r", encoding="utf-8")
#         lines = file.readlines()
#         for line in lines:
#             if line.startswith("#") or line == '\n':
#                 continue
#             elif line.find("=") > 0:
#                 obj_key, obj_value = line.split("=")
#                 if obj_key in obj_keys:
#                     if obj_value.strip("\n") == '':
#                         print(f"Value is missing for key {obj_key}")
#                         return (False, {})
#                     else:
#                         maze_config[obj_key] = obj_value.strip("\n")
#                     status = True
#                 else:
#                     print(f"Skipping unknown key in configuration {obj_key, obj_value}")  # noqa: E501
#             else:
#                 return (False, {})
#     except FileNotFoundError as e:
#         print(str(e))
#         return (False, {})
#     return (status, maze_config)
# def validate_maze_obj(obj: dict[str, Any]) -> tuple[bool, dict[str, Any]]:
#     status = False
#     for key, value in obj.items():
#         try:
#             if key in ["WIDTH", "HEIGHT"]:
#                 obj[key] = int(value)
#                 status = True
#             elif key in ["ENTRY", "EXIT"]:
#                 values = value.strip(" ").split(",")
#                 if len(values) != 2:
#                     return (False, obj)
#                 try:
#                     values = [int(value) for value in values]
#                 except TypeError as e:
#                     print(str(e))
#                     return (False, obj)
#                 obj[key] = tuple(values)
#                 status = True
#             elif key == "PERFECT":
#                 obj[key] = value.lower() == "true"
#                 status = True
#             elif key == "SEED":
#                 obj[key] = value.lower() == "true"
#                 status = True
#             elif key == "ALGORITHM":
#                 obj[key] = value
#                 status = True
#             elif key == "ANIMATE":
#                 obj[key] = value.lower() == "true"
#                 status = True
#             elif key in ["OUTPUT_FILE"]:
#                 status = True
#                 continue
#             else:
#                 print(f"Unknown key in configuration {key, value}")
#         except (TypeError, ValueError) as e:
#             print(str(e))
#             return (False, obj)
#     return (status, obj)

#     # filename = "../config_kwargs.txt"
#     # config.set_defaults()
#     # config.set_parameters(filename, HEIGHT=12, WIDTH=12, ENTRY=(4, 3))
#     # config.show_algorithms()
#     # config.select_algorithm()

import sys
from mazegen import Maze, ConfigParser

def main() -> None:
    if len(sys.argv) != 2:
        print("Your program must be run with the following command: python3 <file_name> <config textfile>")  # noqa: E501
        return
    try:
        config = ConfigParser.from_file(sys.argv[1])
        mazeconfig = config.as_dict()
        print("===Maze===")
        maze = Maze(mazeconfig)
        maze.show()
        # visualize_example("maze_example.txt", "np_maze.txt")
        # maze.print_maze_from_file("np_maze.txt")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()

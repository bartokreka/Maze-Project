# -*- coding: utf-8 -*-
"""
Created on Mon Apr 27 21:21:30 2026

@author: Vagrant
"""
#    N
#    |
# W --- E
#    |
#    S

# from hyperlink import URL
#from mazegen import MazeError

class ConfigClass():
    def __init__(self):
        self.height = None
        self.width = None
        self.entry = (0, 0, )
        self.exit = (0, 0, )
        self.perfect = True
        self.seed = 0
        self.algorithm = None
        self.animate = False
        self.filepath = "../config_kwargs.txt"

    def _set_filepath(self, new_filepath: str) -> None:
        self.filepath = new_filepath

    def set_height(self, height: int) -> None:
        if height < 0:
            height = -height
        self.height = height

    def set_width(self, width: int) -> None:
        if width < 0:
            width = -width
        self.width = width

    def set_entry(self, entry: tuple) -> tuple:
        entry_list = list(entry)
        for i in range(len(entry)):
            if entry_list[i] < 0:
                entry_list[i] = -entry_list[i]
        if self.exit == self.entry:
#            raise MazeError("Exit and entry cannot be the same!")
            print(f'\033[0;91mMazeError:\033[0;0m Exit and entry cannot be the same!') # noqa #501
        self.entry = tuple(entry_list)

    def set_exit(self, maze_exit: tuple) -> tuple:
        maze_exit_list = list(maze_exit)
        for i in range(len(maze_exit)):
            if maze_exit_list[i] < 0:
                maze_exit_list[i] = -maze_exit_list[i]
        if self.exit == self.entry:
#            raise MazeError("Exit and entry cannot be the same!")
            print(f'\033[0;91mMazeError:\033[0;0m Exit and entry cannot be the same!') # noqa #501
        self.exit = tuple(maze_exit_list)

    def set_perfect(self, perfect: bool) -> None:
        self.perfect = perfect

    def set_seed(self, seed: bool) -> None:
        self.seed = seed

    def set_algorithm(self, algorithm: str) -> None:
        self.algorithm = algorithm

    def set_animation(self, animation: bool) -> None:
        self.animate = animation

    def set_defaults(self) -> None:
        filename = "../config_kwargs.txt"
        with open(filename, 'w') as outfile:
            outfile.write(f'HEIGHT={str(self.height)}\n')
            outfile.write(f'WIDTH={str(self.width)}\n')
            outfile.write(f'ENTRY={str(self.entry[0])},{str(self.entry[1])}\n')
            outfile.write(f'EXIT={str(self.exit[0])},{str(self.exit[1])}\n')
            outfile.write(f'PERFECT={str(self.perfect)}\n')
            outfile.write(f'SEED={str(self.seed)}\n')
            outfile.write(f'ALGORITHM={str(self.algorithm)}\n')
            outfile.write(f'ANIMATE={str(self.animate)}\n')

    def set_parameters(self, filename, **kwargs) -> None:
        # parameters = ['HEIGHT', 'WEIGHT', 'ENTRY', 'EXIT', 'PERFECT', \
        #    'SEED', 'ALGORITHM', 'ANIMATE']
        for key, value in kwargs.items():
            if key == 'HEIGHT':
                self.set_height(value)
            elif key == 'WIDTH':
                self.set_width(value)
            elif key == 'ENTRY':
                self.set_entry(value)
            elif key == 'EXIT':
                self.set_exit(value)
            elif key == 'PERFECT':
                self.set_perfect(value)
            elif key == 'SEED':
                self.set_seed(value)
            elif key == 'ALGORITHM':
                self.set_algorithm(value)
            elif key == 'ANIMATE':
                self.set_animation(value)
        with open(filename, 'w') as outfile:
            outfile.write(f'HEIGHT={str(self.height)}\n')
            outfile.write(f'WIDTH={str(self.width)}\n')
            outfile.write(f'ENTRY={str(self.entry[0])},{str(self.entry[1])}\n')
            outfile.write(f'EXIT={str(self.exit[0])},{str(self.exit[1])}\n')
            outfile.write(f'PERFECT={str(self.perfect)}\n')
            outfile.write(f'SEED={str(self.seed)}\n')
            outfile.write(f'ALGORITHM={str(self.algorithm)}\n')
            outfile.write(f'ANIMATE={str(self.animate)}\n')
        # with open(filename, 'w') as outfile:
        #     for arg in kwargs:
        #         outfile.write(f'{arg.upper()}={str(kwargs[arg])}\n')

    def __str__(self) -> None:
        print(f'HEIGHT: {self.height}')
        print(f'WIDTH: {self.width}')
        print(f'ENTRY: {self.entry}')
        print(f'EXIT: {self.exit}')
        print(f'PERFECT: {self.perfect}')
        print(f'SEED: {self.seed}')
        print(f'GENERATING ALGORITHM: {self.algorithm}')
        print(f'SOLVING ALGORITHM: {self.solver}')
        print(f'ANIMATE: {self.animate}')
        print(f'PATH TO THE CONFIG FILE: {self.filepath}')

    def get_algorithms(self) -> dict[str, tuple]:
        algorithms = {"0": ("DFS", "Randomized Depth-First Search Algorithm (default)"),
                      "1": ("PRIM", "Randomized Prim's Algorithm"),
                      "2": ("ELLER", "Eller's Algorithm"),
                      "3": ("KRUSKAL", "Randomized Kruskal's Algorithm"),
                      "4": ("ALDOUS-BRODER", "The Aldous-Broder Algorithm"),
                      "5": ("WILSON", "Wilson's Algorithm"),
                      "6": ("RECDIV", "The Recursive Division Algorithm"),
                      "7": ("HK", "The Hunt-and-Kill Algorithm"),
                      "8": ("SIDEWINDER", "The Sidewinder Algorithm"),
                      "9": ("BINARY TREE", "The Binary Tree Algorithm"),
                      "None": ("None", "None"),
                      "x": ("", "exit")}
        return algorithms

    def show_algorithms(self) -> None:
        algorithms = self.get_algorithms()
    #     # url1 = URL.from_text("https://professor-l.github.io/mazes/")
    #     # url2 = URL.from_text("https://healeycodes.com/generating-mazes")
        [print(f'{num:>4}: {algorithms[num][1]}') for num in algorithms]

    def select_algorithm(self) -> None:
        filename = self.filepath
        print("\nPlease choose a maze-generating algorithm: \n")
        self.show_algorithms()
        selection = input("\n>> Number: ")
        numlist = [str(i) for i in range(11)]
        if selection in numlist:
            algorithm = self.get_algorithms()[selection][0]
            self.set_parameters(filename, ALGORITHM=algorithm)
        elif selection == "None":
            self.set_parameters(filename, ALGORITHM=None)
        elif selection == 'x':
            pass
        else:
            print("\nPlease select one of the available options:")
            self.select_algorithm()


if __name__ == '__main__':
    config = ConfigClass()
    filename = "../config_kwargs.txt"
    config.set_defaults()
    config.set_parameters(filename, HEIGHT=12, WIDTH=12, ENTRY=(4, 3))
    config.show_algorithms()
    config.select_algorithm()

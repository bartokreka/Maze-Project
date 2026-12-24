*This project has been created as part of the 42 curriculum by rbartok and nklemenc.*

### DESCRIPTION
**A-Maze-Ing** is a program that generates and solves a rectangular maze.


A maze is called *perfect*, or *simply connected*, if a unique path connects each cell with  
any other cell, and there are no circular paths (loops, closed circuits) or isolated cells.  
There is therefore only one solution to such a maze. If a maze is not perfect, it is imperfect -  
in this project, this means that there is more than one path from the entry to the exit,  
but isolated cells other than those of the **42** logo or block of cells larger than  
2-by-three or three-by-two are not allowed.

While many resources we looked into consider only square mazes, we also support rectangular mazes.


Lastly, as the *entrance* and *exit* must be inside and all walls are indestructible,  
one never really gets out of our maze, one only gets stuck at another point. 


Here is an example of a configuration file: 
```text
HEIGHT=4
WIDTH=5
ENTRY=0,0
EXIT=4,3
OUTPUT_FILE=maze.txt
PERFECT=True
SEED=42
ALGORITHM=DFS
SOLVER=bfs
SHOW_PATH=True
```
which generates a maze using the depth-first search algorithm, solves it, shows it in the terminal and  
writes a text file `maze.txt`:  
```text
D3D13
BC56A
A917A
C6C56

0,0
4,3
ESEENESSS
```
Every cell is one hexadecimal digit, the sum of its closed walls: north = 1, east = 2, south = 4, west = 8.  
The maze is followed by the entry, the exit and the path between them, written as directions (N, E, S, W).

These settings are required:

| Setting | Meaning |
|---|---|
| `HEIGHT` | number of rows, a positive integer |
| `WIDTH` | number of columns, a positive integer |
| `ENTRY`, `EXIT` | cells written as `x,y` (column, row), counted from `0,0` in the top left corner; they must be inside the maze and outside the **42** logo |
| `PERFECT` | `True` for a perfect or `False` for an imperfect maze (*see below*) |
| `OUTPUT_FILE` | name of the file the maze is written to |

and these are optional:

| Setting | Default | Meaning |
|---|---|---|
| `SEED` | `42` | any integer; the same seed and settings always give the same maze |
| `ALGORITHM` | `DFS` | the maze-generating algorithm, `DFS` or `KRUSKAL` |
| `SOLVER` | `bfs` | the maze-solving algorithm, `bfs` or `hands_on_wall`; an imperfect maze is always solved with `bfs` |
| `SHOW_PATH` | `False` | `True` also draws the solution in the terminal |

Lines starting with `#` are comments, and unknown settings are ignored.

The **42** logo is drawn in mazes with at least 7 rows and 9 columns; smaller mazes do not have it.

We have yet to `ANIMATE` our maze-creation and solving. The setting is ignored for now.


#### Generating a maze

The **Randomized Depth-First Algorithm** carves a path until it reaches the outer wall, or until all cells have been visited.  
It first picks a random cell on the maze board and then, also randomly,  
one of the four neighbours. It removes the current cell's wall and the neighbour cell's corresponding wall  
and then moves into the neighbouring cell. The procedure is repeated until all cells have been visited. 

More precisely, a starting cell is chosen pseudorandomly from the board. The default seed value is 42, but the user  
can enter a custom value. Then, one of the four directions is selected pseudorandomly from a shuffled list of directions,
and if (i) it falls within the border of the maze, (ii) but outside the area of the logo, and
(iii) it has not yet been visited, a wall is opened between the current cell and this neighbour, and we visit this new  
neighbour (and add it onto the list of visits).

```text
-----------------        -----------------      -----------------       -----------------
|   |   |   |   |        |   |   | o |   |      |   | o     |   |       | o         |   |     
-----------------        ---------   -----      ---------   -----       ---------   -----
|   |   | o |   |  >>>   |   |   |   |   |  >>> |   |   |   |   |  >>>  |   |   |   |   |  
-----------------        -----------------      -----------------       -----------------
|   |   |   |   |        |   |   |   |   |      |   |   |   |   |       |   |   |   |   |  
-----------------        -----------------      -----------------       -----------------
```
We, of course, take care that no walls are removed from the 18 cells of the logo.

If it always started at (0, 0) and tried the directions in the same order, it would be the (not randomized) DFS.  
The rDFS is the default algorithm in the project.

*Note:* If, instead of selecting a random starting cell, we started from the `ENTRY` and continued  
until all the cells have been visited *and* we reached the `EXIT`, we could both generate and solve a maze.  

With the **Kruskal algorithm**, a maze is popping up one edge - that is, one connection between cells -  
at a time, and all over the maze board. At first, every cell is a group of its own. The walls between the cells  
are visited in a random order. If the cells on the two sides of a wall belong to different groups, the wall is  
opened and the groups are joined; if they already belong to the same group, the wall stays, because opening it  
would make a loop. In the end all cells are in one group, and the maze is perfect.

Both algorithms generate perfect mazes, so how do you create an **imperfect maze**? We added a function  
which opens some more walls in a finished perfect maze. It picks 22 % of the cells and opens one random wall of each,  
except in the outermost cells and in the area of the **42** logo with one cell around it (7 x 9 = 63).  
For example, in a 12-by-12 maze, 0.22 * (144 - 63 - 2 * 12 - 2 * 10) = 0.22 * 37 => 8 cells are picked.  
Some of the picked walls may already be open, so fewer than 8 new openings are possible.

#### Solving a maze 

The **Hand-On-the-Wall Algorithm** is suitable for solving a perfect maze and it does what it says:  
to find a way from a real-life labyrinth, one keeps one hand on the wall and follows it. We use the left hand: in every  
cell we try to turn left, then to go straight on, then to turn right, and if nothing else is possible, we turn back.  
The path is usually not the shortest one, because it includes the dead ends we walked into.

The **Breadth-First Algorithm** visits the cells in the order of their distance from the entry and returns the  
shortest path. In our implementation, the cells waiting to be visited are in a queue, and for each cell we remember  
the one we came from. When we reach the exit, we follow these cells back to the entry to get the path.



#### But... how can I see it?

The maze pops up in your terminal and you can try to solve it yourself. `IN` is the entry, `EX` is the exit and `##`  
are the closed cells of the **42** logo. If you give up, set `SHOW_PATH=True` and the solution appears as dots.  
This is the maze from the example above:
```text
+--+--+--+--+--+
|IN ..|   .. ..|
+--+  +--+  +  +
|  |.. .. ..|..|
+  +--+--+--+  +
|  |        |..|
+  +  +  +--+  +
|     |      EX|
+--+--+--+--+--+
```
Each cell is three characters wide, so a maze with up to 26 columns fits into a terminal with 80 columns.

We are also working on rendering the maze in Matplotlib using Pyplot (`MazePlotClass.py`), but it is not connected  
to the program yet.


### INSTRUCTIONS
Download or clone the repository:  
```bash
git clone https://codeberg.org/edmon/A_Maze_Ing/src/branch/final_branch A_Maze_Ing
```
move into it
```bash
cd A_Maze_Ing
```
install the required packages (preferably in a virtual environment)
```bash
make install
```
and run 
```bash
make run
```
which is the same as
```bash
python3 a_maze_ing.py config.txt
```
and does the magic. You can change the parameters by modifying the `config.txt` file, or write your own  
configuration file and use its name instead of `config.txt`.

#### Project structure
```bash
A_Maze_Ing
|	
|-- a_maze_ing.py
|-- config.txt
|-- maze.txt
|-- Makefile
|-- requirements.txt
|-- README.md
|-- pyproject.toml
|-- mazegen
        |-- __init__.py
        |-- ConfigParser.py
        |-- MazeClass.py
        |-- MazePlotClass.py
        |-- generating_algorithms
        |       |-- __init__.py
        |       |-- dfs.py
        |       |-- dfs_generate_and_solve.py
        |       |-- dfs_2starting_points.py
        |       |-- kruskal.py
        |
        |-- solving_algorithms
        |       |-- bfs.py
        |       |-- hand_on_wall.py
        | 
        |-- visualizer
                |-- __init__.py
                |-- ascii_maze.py
```
### RESOURCES


For maze solving algorithms read some articles: [Depth-First Search](https://medium.com/basecs/demystifying-depth-first-search-a7c14cccf056)

[DFS and BFS comparison](https://web.stanford.edu/class/cs106b-8/lectures/backtracking-optimization/Lecture13.pdf)



#### Mazes on websites...
**Think Labyrinth!** by Walter D. Pullen. https://www.astrolog.org  
**Maze Generation: Algorithm Recap** by Jamis Buck. https://weblog.jamisbuck.org/2011/2/7/maze-generation-algorithm-recap  
**Maze Generation Algorithms - An Exploration.** https://professor-l.github.io/mazes/  
**Generating Mazes** by Andrew Healey. healeycodes.com/generating-mazes  
**MazeGeneration Algorithm - Depth First Search** https://www.algosome.com/articles/maze-generation-depth-first.html  
**MazeGeneration** by Nacer Kroudir https://github.com/NacerKROUDIR/MazeGeneration  
**Maze-generation Algorithm** https://en.wikipedia.org/wiki/Maze_generation_algorithm

#### ... and in papers  
Victor Bellot *et al.*. **How To generate Perfect Mazes?** 


#### Technical  
[PyMaze](https://github.com/jostbr/pymaze) for inspiration and folder/file structure as well as logical code separation and responsibility split between classes 

**Python Virtual Environment** https://www.w3schools.com/python/python_virtualenv.asp
**NumPy** https://numpy.org/doc/stable/  
**Matplotlib**  https://matplotlib.org/stable/index.html or some (better) alternatives:
- **Seaborn** https://seaborn.pydata.org/   
- **ggplot2** https://ggplot2.tidyverse.org/articles/ggplot2.html

**About the .toml file** https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#writing-pyproject-toml linked from  
https://packaging.python.org/en/latest/tutorials/packaging-projects/
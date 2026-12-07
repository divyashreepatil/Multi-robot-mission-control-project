import sys
from pathlib import Path


sys.path.insert(                  #adding planner folderr
    0,
    str(Path(__file__).resolve().parents[1] / "warehouse_sim")
)

from path_planner import astar, inflate_obstacles, prune_path, grid_to_world


def test_unreachable_goal():

    grid = __import__("numpy").zeros((5, 5), dtype=int)      #5x5 grid


    grid[:, 2] = 1           #create a wall

    start = (2, 0)
    goal = (2, 4)

    path = astar(grid, start, goal)

    assert path is None


def test_start_equals_goal():
    import numpy as np

    grid = np.zeros((5, 5), dtype=int)

    start = (2, 2)
    goal = (2, 2)

    path = astar(grid, start, goal)

    assert path == [start]


def test_narrow_corridor():
    import numpy as np


    grid = np.ones((15, 15), dtype=int)        #map with obstacles


    grid[3:12, 1:14] = 0


    inflated_grid = inflate_obstacles(grid, 4)

    start = (7, 5)
    goal = (7, 9)

    path = astar(inflated_grid, start, goal)

    assert path is not None
    assert path[0] == start
    assert path[-1] == goal
def test_prune_path():
    path = [
        (0, 0),
        (0, 1),
        (0, 2),
        (1, 2),
        (2, 2)
    ]

    result = prune_path(path)

    assert result == [(0, 0), (0, 2), (2, 2)]


def test_prune_empty_path():
    assert prune_path(None) is None


def test_grid_to_world():
    map_info = {
        "resolution": 0.05,
        "origin": [-5.1, -4.1, 0]
    }

    path = [(0, 0), (163, 203)]

    result = grid_to_world(path, map_info)

    assert result == [(-5.07, 4.08), (5.08, -4.07)]

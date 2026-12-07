
import heapq
from obstacle_inflation import inflation_cells
import numpy as np
from PIL import Image
import yaml


def load_map():  #It will load the warhouse map

    map_path = "../maps/warehouse_map.pgm"
    yaml_path = "../maps/warehouse_map.yaml"


    with open(yaml_path, 'r') as file:
        map_info = yaml.safe_load(file)      #read all the map information


    image = Image.open(map_path).convert('L')    #opens the image of m ap created 


    grid = np.array(image)          #convert image into number grid


    grid = np.where(grid > 200, 0, 1)   #check for free and occupied cells

    return grid, map_info


def inflate_obstacles(grid, inflation_cells): # Inflate obstacles to keep the robot away from them

    inflated_grid = grid.copy()    #copy of the original map

    rows, cols = grid.shape

    for row in range(rows):              # Check every cell in the map
        for col in range(cols):

            if grid[row, col] == 1:                # Check if current cell is an obstacle

                for dr in range(-inflation_cells, inflation_cells + 1):      # Check nearby cells around the obstacle
                    for dc in range(-inflation_cells, inflation_cells + 1):

                        new_row = row + dr         # Calculate the position of the nearby cell
                        new_col = col + dc

                        if (0 <= new_row < rows and         # check the cell is in the map
                            0 <= new_col < cols):

                            inflated_grid[new_row, new_col] = 1       # then mark the nearby cell as an obstacle

    return inflated_grid


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) #calculated the distance to the goal using manhanttan distance 



def astar(grid, start, goal): #a* alogrithm
    open_list = [(0, start)]
    came_from = {}
    cost = {start: 0}

    while open_list:

        _, current = heapq.heappop(open_list)

        if current == goal:
            path = [goal]
            while path[-1] != start:
                path.append(came_from[path[-1]])
            return path[::-1]

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:

            next_cell = (current[0] + dr, current[1] + dc)
            r, c = next_cell

            if (0 <= r < grid.shape[0] and
                0 <= c < grid.shape[1] and grid[r, c] == 0):

                new_cost = cost[current] + 1

                if next_cell not in cost or new_cost < cost[next_cell]:

                    cost[next_cell] = new_cost
                    came_from[next_cell] = current

                    priority = new_cost + heuristic(next_cell, goal)
                    heapq.heappush(open_list, (priority, next_cell))

    return None

def prune_path(path): # remove unnecessary points from the path

    if not path:
        return None

    waypoints = [path[0]]


    for i in range(1, len(path) - 1): # Keep only points where direction changes

        old_row = path[i][0] - path[i-1][0]
        old_col = path[i][1] - path[i-1][1]

        new_row = path[i+1][0] - path[i][0]
        new_col = path[i+1][1] - path[i][1]

        if (old_row, old_col) != (new_row, new_col):
            waypoints.append(path[i])

    waypoints.append(path[-1])

    return waypoints

def grid_to_world(path, map_info): #converts the grid cells into coordinates 

    resolution = map_info["resolution"]  #map resolution (each cell represents 0.05 metres)
    origin_x, origin_y = map_info["origin"][:2] #map's starting world coordinates
    height = 164    #map height in pixels

    waypoints = []    #keep the converted waypoints

    for row, col in path:

        x = origin_x + (col + 0.5) * resolution # Calculate the real-world X coordinate

        y = origin_y + (height - row - 0.5) * resolution #Calculate the real-world Y coordinate



        waypoints.append((round(x, 2), round(y, 2))) #Add coorinates to waypoint list

    return waypoints



if __name__ == "__main__":        #Testing of a* and path pruning

    grid, map_info = load_map()

    grid = inflate_obstacles(grid, inflation_cells)

    start = (80, 20)
    goal = (80, 180)

    path = astar(grid, start, goal)

    if path:
        print("Path found!")
        print("Original path length:", len(path))

        waypoints = prune_path(path)
        world_waypoints = grid_to_world(waypoints, map_info)

        print("World waypoints:", world_waypoints)

        print("Waypoints after pruning:", len(waypoints))

    else:
        print("No path found!")




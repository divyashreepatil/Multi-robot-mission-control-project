
import math

robot_radius = 0.105   #TurtleBot3 Burger footprint radius


safety_margin = 0.05  #Extra safety distance



resolution = 0.05  # Map resolution


inflation_cells = math.ceil(
    (robot_radius + safety_margin) / resolution  # Calculate inflation cells
)

print("Robot radius:", robot_radius, "m")
print("Safety margin:", safety_margin, "m")
print("Inflation cells:", inflation_cells)

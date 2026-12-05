
from PIL import Image, ImageDraw

# Warehouse map settings
resolution = 0.05
width = 204
height = 164

# Create white map (free space)
img = Image.new("L", (width, height), 255)
draw = ImageDraw.Draw(img)

# Convert warehouse coordinates to image pixels
def world_to_pixel(x, y):
    px = int((x + 5.1) / resolution)
    py = int((4.1 - y) / resolution)
    return px, py

# Draw rectangular obstacles
def draw_box(cx, cy, sx, sy):
    x1, y1 = world_to_pixel(cx - sx / 2, cy + sy / 2)
    x2, y2 = world_to_pixel(cx + sx / 2, cy - sy / 2)
    draw.rectangle((x1, y1, x2, y2), fill=0)

# Four boundary walls
draw_box(-5, 0, 0.2, 8)
draw_box(5, 0, 0.2, 8)
draw_box(0, 4, 10, 0.2)
draw_box(0, -4, 10, 0.2)

# Three shelves
draw_box(-2, 0, 0.8, 2)
draw_box(0, 0, 0.8, 2)
draw_box(2, 0, 0.8, 2)

# Save occupancy grid image
img.save("warehouse_map.pgm")

print("Warehouse occupancy map created successfully!")

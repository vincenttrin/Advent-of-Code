# --- Day 6: Obscured Airfield ---
# Visibility from the storms is so bad that you don't even notice the towering control tower until you're almost right next to it. 
# Although there haven't been any planes in or out recently, an entire delivery of pixie dust is still here from one of the last planes 
# that made it in. Since it's not a very safe substance to handle, the Elves shoo you away while they transfer it to the train.

# Because no planes are flying, the airfield staff are taking this opportunity to install a completely new airfield lighting system. 
# The lighting system is a large, square grid of lights; each light is connected to the orthogonally (not diagonally) adjacent lights by wires.

# There's just one problem: the lighting system is currently all tangled up, and the Elves are having trouble untangling it. 
# Fortunately, it comes with an instruction manual (your puzzle input) which describes which lights are connected to which other lights.

# For example, suppose you had the following instruction manual:

# 7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3

# Each line of text contains the ID of a light, a dash, and then a comma-separated list of other light IDs that the first light is connected to. 
# So, the line 7-8 means "light 7 is connected to light 8", while the line 5-7,6,2 means "light 5 is connected to light 7, light 6, and light 2" 
# (but says nothing about whether lights 7, 6, or 2 are connected with each other). 
# Connections aren't directional; 1-2 means the same thing as 2-1.

# Visually, the above example unfolds into the following shape:

# 4--9--2
# |  |  |
# 1--6--5
# |  |  |
# 3--8--7
# To begin, the Elves would like to know the ID of the light which is exactly in the middle of the grid. 
# In the above example, the ID of the light in the middle of the grid is 6.

# Analyze the wire connections described in the instruction manual. What is the ID of the light which is exactly in the middle of the grid?
from collections import defaultdict, deque
import re
with open("2026/inputs/d6.txt", "r", encoding="utf-8") as file:

    # Build the Grid
    cont = file.read().splitlines()
    lights = defaultdict(set)
    for rel in cont:
        line = re.split(r"-|,", rel)
        for i in line[1:]:
            lights[line[0]].add(i)
            lights[i].add(line[0])

    # run BFS on all edge nodes. track the node with the longest distance to an edge.
    q = deque()
    seen = set()
    # light id, distance from edge
    middle = (0, 0)
    # initialize q with all boundary nodes
    for light, connections in lights.items():
        if len(connections) < 4:
            q.append((light, 0))

    # BFS implementation    
    while q:
        cur = q.popleft()
        seen.add(cur[0])
        # farthest point from corner check
        if cur[1] > middle[1]:
            middle = cur
        # add to the q
        for light in lights[cur[0]]:
            if light not in seen:
                q.append((light, cur[1] + 1))

    print("Part 1 Answer: ", int(middle[0]))

# --- Part Two ---
# Based on your analysis, the Elves start to untangle the giant grid of lights and wires. 
# Directly connected lights are all the same distance apart, and the wires neatly form squares with lights at the corners. 
# However, they quickly realize a new problem: they don't know the correct orientation for the grid!

# Fortunately, the lighting system also comes with a method that can be used to set up the grid in exactly the correct orientation 
# by putting the lights with IDs 1, 2, and 3 at specific coordinates:

# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.

# After flipping and rotating the grid appropriately to line up those lights at the necessary positions, 
# the lighting system is correctly oriented.

# In the above example, if you were to instead place the light with ID 1 at 11,20, place the light with ID 2 at 10,22, 
# and place the light with ID 3 at 12,20, then the light with ID 7 would end up at coordinates 12,22. 
# (This example uses much smaller coordinates for light IDs 1, 2, and 3 because it unfolds into a much smaller shape than your actual input. 
# Your actual input should use the three coordinates in the list above.)

# Once the lighting system is correctly positioned, what are the coordinates of the light with ID 2026?

light_map = {1: (47,30),
             2: (29,59),
             3: (56,35)}
def shift(p, dx, dy):
    return (p[0] + dx, p[1] + dy)

def corner_bfs(corner, lights):
    distance_map = {corner[0]: corner[1]}
    q = deque()
    q.append(corner)
    seen = {corner[0]}

    while q:
        id, dis = q.popleft()

        for neighbor in lights[id]:
            if neighbor not in seen:
                seen.add(neighbor)
                q.append((neighbor, dis + 1))
                distance_map[neighbor] = dis + 1
    return distance_map

def gen_cord(d0, d1, width):
    cords = defaultdict()

    for id, dis0 in d0.items():
        dis1 = d1[id]
        x = (dis0 - dis1 + width) / 2
        y = (dis0 + dis1 - width) / 2
        cords[id] = (int(x), int(y))


    return cords

q = deque()
corners = []
# Idenitfy Corners
for id, con in lights.items():
    if len(con) == 2:
        corners.append(id)

# tracks distance from first corner
c0_dis = corner_bfs((corners[0], 0), lights)

# find an adjacent corner
adj = float("Infinity")
adj_corner = None
for cor in corners[1:]:
    if c0_dis[cor] < adj:
        adj_corner = cor
        adj = c0_dis[cor]

# second bfs on adjacent corner
c1_dis = corner_bfs((adj_corner, 0), lights)

# go through both distances from each corner and calculate the coordinate
cords = gen_cord(c0_dis, c1_dis, adj)

# find transformation
orientations = [
    lambda x, y: (x, y),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (-x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, x),
    lambda x, y: (y, -x),
    lambda x, y: (-y, -x),
]
p2_res = None
for t in orientations:
    p1 = t(*cords['1'])
    p2 = t(*cords['2'])
    p3 = t(*cords['3'])
    dx = light_map[1][0] - p1[0]
    dy = light_map[1][1] - p1[1]

    s2 = shift(p2, dx, dy)
    s3 = shift(p3, dx, dy)

    if (light_map[2] == s2 and
        light_map[3] == s3):
        p2_res = shift(t(*cords['2026']), dx, dy)
        break

print("Part 2 Answer: ", f"{p2_res[0]},{p2_res[1]}")
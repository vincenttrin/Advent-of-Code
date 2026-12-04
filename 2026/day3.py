# --- Day 3: Foggy Forest ---
# The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

# The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

# That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

# The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

# For example, each of these small maps contains one square:

# #...#
# .....
# .....
# .....
# #...#
# .#..#
# .....
# .....
# .#..#
# .....
# .....
# .....
# .##..
# .##..
# .....
# #.###
# .##.#
# ##.##
# .#.#.
# .##.#
# These maps each contain two squares:

# #..#
# .##.
# .##.
# #..#
# #...#
# .....
# ..#.#
# .....
# #.#.#
# #...#..
# .......
# ..#...#
# .......
# #...#..
# .......
# ..#...#
# .##..
# .##.#
# .....
# #.##.
# ..##.
# This map contains 5 squares (four small and one large):

# #.#.#
# .....
# #.#.#
# .....
# #.#.#
# This map contains 30 squares:

# #####
# #####
# #####
# #####
# #####
# Analyze your map of all the trees in the area. How many squares does the map contain?

# --- Part One ---

with open("2026/inputs/d3.txt", "r", encoding="utf-8") as file:
    # find the biggest square possible
    forest = file.read().splitlines()
    square = len(forest)
    p1_res = 0
    # iterate through all squares from size sq to 2
    for sq in range(square - 1, 2, -1):

        # input is a square, we only need to track one measurement
        # iterate through line by line, breaking/continuing when out of bounds
        x = 0
        y = 0
        while sq + x < square and sq + y < square:
            # check 4 corners
            if forest[x][y] == '#' and forest[x + sq][y] == '#' and forest[x][y + sq] == '#' and forest[x + sq][y + sq] == '#':
                p1_res += 1

            # move square to the right
            x += 1

            # move square down a row
            if x + sq == square:
                x = 0
                y += 1

            if y + sq == square:
                break

    print("Part 1 Answer: ", p1_res)

# --- Part Two ---
# As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!

# Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:

# #...#
# .....
# .....
# .....
# #...#

# .#...
# ....#
# .....
# #....
# ...#.

# ..#..
# .....
# #...#
# .....
# ..#..

# ....#..
# .......
# #......
# .......
# ......#
# .......
# ..#....
# These maps each contain 6 squares (four small squares, a medium square, and a large square):

# #..#..#
# .......
# .......
# #..#..#
# .......
# .......
# #..#..#
# ..#....
# ....#..
# .#....#
# ...#...
# #....#.
# ..#....
# ....#..
# This map contains 5 squares:

# #.###
# .##.#
# ##.##
# .#.#.
# .##.#
# This map contains 196 squares:

# #######
# #######
# #######
# #######
# #######
# #######
# #######
# Analyze your map again. Allowing for rotated squares, how many squares does the map contain?

with open('2026/inputs/d3.txt', 'r', encoding='utf-8') as file:
    forest = file.read().splitlines()
    square = len(forest)

    
    p2_res = 0
    # iterate through each size square possible
    for sq in range(square - 1, 0, -1):

        # starting point
        x, y = 0, 0

        while x < square - 1 and y + sq < square:
            
            # check reg squares
            x1 = x + sq
            y1 = y

            x2 = x + sq
            y2 = y + sq

            x3 = x
            y3 = y + sq
            if (x + sq < square
                and forest[y][x] == '#' 
                and forest[y1][x1] == '#' 
                and forest[y2][x2] == '#'
                and forest[y3][x3] == '#'): 
                p2_res += 1

            # check diagonal squares
            # set variables for each point, origin always stays at x, y
            for _ in range(sq - 1):
                # turn the square
                x1 -= 1
                y1 += 1

                x2 -= 2

                x3 -= 1
                y3 -= 1
                
                # check sides are in bounds
                if (x1 < square
                    and x3 >= 0):
                    if (forest[y][x] == '#'
                            and forest[y1][x1] == '#'
                            and forest[y2][x2] == '#'
                            and forest[y3][x3] == '#'):
                        p2_res += 1
                        # p2_res.add(((x,y), (x+sq, y), (x+sq, y+sq), (x, y+sq)))

            # move square to the right
            x += 1

            # move square down a row
            if x + 1 == square:
                x = 0
                y += 1

            if y + sq == square:
                break

    print("Part 2 Answer: ", p2_res)
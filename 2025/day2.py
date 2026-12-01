# Dial starts at 50
pointer = 50
num_of_val = 100
password = 0
with open("2025/inputs/d1.txt", "r", encoding="utf-8") as file:

    # iterate through each line
    for line in file:

        # direction of the movement
        dir = line[0]

        # distance of the movement
        dis = int(line[1:])
        # remove multiple rotations from the distance
        dis = dis % num_of_val

        if dir == "L":
            pointer -= dis
            if pointer < 0: pointer += num_of_val
        if dir == "R":
            pointer += dis
            if pointer > 99: pointer -= num_of_val
        # increment pointer if it's at 0
        if pointer == 0: password += 1

    print("answer: ", password)
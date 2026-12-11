# --- Day 7: Lava Flows ---
# The Elves bring the train to a stop at the base of a large volcano. An entire barrel of quantum uncertainty has been 
# buried here under the ash and volcanic rock for security reasons.

# For additional security reasons (and definitely not just because the Elf responsible for bringing 
# the shovel forgot to bring the shovel), the Elves didn't bring the shovel.

# Fortunately, there is an emergency backup shovel nearby, which can be found by following the very convenient emergency 
# backup shovel location instructions (your puzzle input) that one of the Elves keeps taped to the inside of his hat at all times.

# The location instructions describe a set of 2D locations, each named by a unique sequence of capital letters. 
# The locations are described in the following ways:

# X is at 123,456 means that location X is at coordinates 123,456.

# Y is -2,+8 from X means that location Y's coordinates can be found by starting at location X and then going -2,+8 from there. 
# (So, if X were at 123,456, then Y would be at 121,464.)

# Z is between X and Y means that location Z is exactly halfway between locations X and Y. 
# (So, if X were at 123,456 and Y were at 121,464, then Z would be at 122,460.)

# For example:

# A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B
# You can find the SHOVEL by following the instructions as necessary:

# SHOVEL is between F and C. F is at 9960,13817, but C is unknown.
# C is -91,+60 from D, but the location of D is unknown.
# D is between E (at 10379,13888) and B (unknown).
# B is +17,-161 from A (which is at 10606,13707). So, B must be at 10623,13546.
# Now that B and E are known, D must be exactly halfway between them at 10501,13717.
# That means C must be at 10410,13777 (-91,+60 from D).
# Since SHOVEL is exactly halfway between F (9960,13817) and C, SHOVEL must be at 10185,13797.
# So, in this example, the SHOVEL is at 10185,13797.

# As he hands you the document from the inside of his hat, the Elf warns you to be careful; 
# there are a lot of extra unrelated instructions in there for non-shovel things. What are the coordinates of the SHOVEL?
from collections import defaultdict, deque, namedtuple
from fractions import Fraction
import math
import re

# kind is "at", "from" or "between"
#   at:      a is at (dx, dy)
#   from:    a = b + (dx, dy)
#   between: a is halfway between b and c
Instr = namedtuple("Instr", ["kind", "a", "b", "c", "dx", "dy"])

def parse(line):
    parts = re.split(r"[ ,]+", line)
    if parts[2] == "at":
        return Instr("at", parts[0], None, None, int(parts[3]), int(parts[4]))
    if parts[2] == "between":
        return Instr("between", parts[0], parts[3], parts[5], 0, 0)
    return Instr("from", parts[0], parts[5], None, int(parts[2]), int(parts[3]))

def solve(ins, known):
    # an instruction can be solved for whichever one of its names is still unknown
    unknown = [p for p in (ins.a, ins.b, ins.c) if p and p not in known]
    if len(unknown) != 1:
        return None
    target = unknown[0]

    if ins.kind == "at":
        return target, (ins.dx, ins.dy)

    if ins.kind == "from":
        if target == ins.a:
            bx, by = known[ins.b]
            return target, (bx + ins.dx, by + ins.dy)
        ax, ay = known[ins.a]
        return target, (ax - ins.dx, ay - ins.dy)

    # between
    if target == ins.a:
        (bx, by), (cx, cy) = known[ins.b], known[ins.c]
        return target, ((bx + cx) // 2, (by + cy) // 2)
    other = ins.c if target == ins.b else ins.b
    (ax, ay), (ox, oy) = known[ins.a], known[other]
    return target, (2 * ax - ox, 2 * ay - oy)

def locate(instructions):
    # file every instruction under each name it mentions
    by_name = defaultdict(list)
    for ins in instructions:
        for p in (ins.a, ins.b, ins.c):
            if p:
                by_name[p].append(ins)

    # start from the fixed points and push outward: whenever a point becomes known,
    # any instruction mentioning it that is now down to one unknown gets solved
    known = {}
    queue = deque()
    for ins in instructions:
        if ins.kind == "at":
            known[ins.a] = (ins.dx, ins.dy)
            queue.append(ins.a)

    while queue:
        point = queue.popleft()
        for ins in by_name[point]:
            result = solve(ins, known)
            if result:
                name, coords = result
                known[name] = coords
                queue.append(name)
    return known

with open('2026/inputs/d7.txt', 'r', encoding='utf-8') as file:
    instructions = [parse(line) for line in file.read().splitlines()]

known = locate(instructions)
print("Part 1 Answer: ", f"{known["SHOVEL"][0]},{known["SHOVEL"][1]}")

# --- Part Two ---
# The Elves excitedly locate the shovel under a pile of excellent metamorphic rocks! Unfortunately, there's another problem.

# As an even further layer of security, the Elves also don't actually know where the barrel of quantum uncertainty was buried.

# Fortunately, the Elf who gave you the instructions remembers one important detail: they buried it under a giant X.

# Check your location instructions again. What are the coordinates of the X?

# an equation is (coeffs, rhs_x, rhs_y) where coeffs maps name -> coefficient,
# e.g. "DF is between NN and CK" -> ({"DF": 2, "NN": -1, "CK": -1}, 0, 0)

def to_equation(ins):
    # at:      a = (dx, dy)
    if ins.kind == 'at':
        return ({ins.a: 1}, ins.dx, ins.dy)
    # from:    a - b = (dx, dy)
    if ins.kind == 'from':
        return ({ins.a: 1, ins.b: -1}, ins.dx, ins.dy)
    # between: 2a - b - c = (0, 0)
    if ins.kind == 'between':
        return ({ins.a: 2, ins.b: -1, ins.c: -1}, 0, 0)

def substitute(equation, known):
    # move every name with a value over to the constants side and drop it from coeffs
    old_coeff, rhs_x, rhs_y = equation
    new_coeff = {}
    for p in old_coeff:
        if p in known:
            rhs_x -= old_coeff[p] * known[p][0]
            rhs_y -= old_coeff[p] * known[p][1]
        else:
            new_coeff[p] = old_coeff[p]
    return new_coeff, rhs_x, rhs_y

def substitute_known(equations, known):
    # equations left with no coeffs are fully solved already and can be dropped
    eqs = []
    for equation in equations:
        new_coeff, rhs_x, rhs_y = substitute(equation, known)
        if new_coeff:
            eqs.append((new_coeff, rhs_x, rhs_y))
        else:
            assert rhs_x == 0 and rhs_y == 0
    return eqs

def eliminate(equations):
    # repeatedly pick an equation (fewest terms first) and one of its names as the pivot,
    # then cancel that name out of every other equation that mentions it
    # an equation reduced to 0 = 0 is redundant, 0 = nonzero means a bug
    # returns the pivots in the order they were chosen: [(name, equation), ...]
    pool = [(dict(coeffs), rhs_x, rhs_y) for coeffs, rhs_x, rhs_y in equations]
    pivots = []
    while pool:
        # sizes change as names cancel, so find the smallest again every round
        i = min(range(len(pool)), key=lambda i: len(pool[i][0]))
        p_coeffs, p_x, p_y = pool.pop(i)
        # prefer a name with coefficient +-1 to keep the numbers small
        name = next((n for n, c in p_coeffs.items() if abs(c) == 1), next(iter(p_coeffs)))

        remaining = []
        for coeffs, rhs_x, rhs_y in pool:
            if name in coeffs:
                # E = E - m * pivot, with m chosen so name cancels out
                m = Fraction(coeffs[name], p_coeffs[name])
                for n, c in p_coeffs.items():
                    coeffs[n] = coeffs.get(n, 0) - m * c
                    if coeffs[n] == 0:
                        del coeffs[n]
                rhs_x -= m * p_x
                rhs_y -= m * p_y
            if coeffs:
                remaining.append((coeffs, rhs_x, rhs_y))
            elif rhs_x != 0 or rhs_y != 0:
                raise ValueError("instructions contradict each other")
        pool = remaining
        pivots.append((name, (p_coeffs, p_x, p_y)))
    return pivots

def back_substitute(pivots):
    # walk the pivots last to first, plugging already solved names into each one
    # a pivot that still has other names left after that is not determined
    # returns {name: (x, y)} for every determined name
    solved = {}
    for name, equation in reversed(pivots):
        coeffs, rhs_x, rhs_y = substitute(equation, solved)
        # what's left is k * name = (rhs_x, rhs_y) if every other name was solved
        if list(coeffs) == [name]:
            k = coeffs[name]
            solved[name] = (Fraction(rhs_x) / k, Fraction(rhs_y) / k)
    return solved

def verify(instructions, solved):
    # every instruction whose names are all solved should hold exactly
    # also worth checking every solved value is a whole number (Fraction denominator 1)
    for ins in instructions:
        coeff, x, y = substitute(to_equation(ins), solved)
        if not coeff and (x or y):
            raise ValueError("Instructions contradict each other")

    for x, y in solved.values():
        if x != int(x) or y != int(y):
            assert ValueError(f"Fraction in sovled values: {x}, {y}")

equations = [to_equation(ins) for ins in instructions]
pivots = eliminate(substitute_known(equations, known))
solved = known | back_substitute(pivots)
verify(instructions, solved)
print("Part 2 Answer: ", f"{solved["X"][0]},{solved["X"][1]}")

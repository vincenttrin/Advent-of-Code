# --- Day 8: Word Pass ---
# This mountain pass is the only entrance to a large underground neutrino collector, 
# and so the Elves made sure to put a dedicated train station here for easy neutrino transportation.

# To access the facility, you need to know a special word which acts as the password for the pass. 
# The pass password word used to be too easy to guess, so now the Elves instead generate it anticryptographically 
# from a seed and some parameters (your puzzle input). Once generated, you can pass the pass password word challenge 
# by passing the pass password word to the pass facility warden.

# The seed is a small string of letters that act as the starting point for the string extension algorithm. 
# The algorithm lets you generate a much longer string of letters from the seed. 
# The parameters tell you which letters in the much longer string are the actual password.

# The algorithm extends the seed into a much longer string over a series of steps. 
# Each step takes the string from the previous step as input and produces a new, longer string. 
# (On step 1, there is no previous step, and so its input is the seed.)

# On each step N (starting with N=1), find the N letters that start from the Nth letter in the string, 
# and copy those letters in the reverse order to the end of the string. 
# So, step 1 would use just the first letter of the string, 
# step 2 would use the 2 letters starting with the 2nd letter in the string, 
# step 3 would use the 3 letters starting with the 3rd letter in the string, and so on.

# For example, suppose you had the following situation:

# Seed: abcde
# Password start: 60
# Password length: 8
# First, use the algorithm to extend the seed until it is long enough to contain the password. 
# In this diagram, ^ points at the letters that are about to be copied, and v points at where 
# those letters ended up (in reverse order) after that step completed:

# Step 1:
# abcde
# ^    v
# abcdea

# Step 2:
# abcdea
#  ^^   vv
# abcdeacb

# Step 3:
# abcdeacb
#   ^^^   vvv
# abcdeacbedc

# Step 4:
# abcdeacbedc
#    ^^^^    vvvv
# abcdeacbedccaed

# Step 5:
# abcdeacbedccaed
#     ^^^^^      vvvvv
# abcdeacbedccaedebcae

# Step 6:
# abcdeacbedccaedebcae
#      ^^^^^^         vvvvvv
# abcdeacbedccaedebcaecdebca

# Step 7:
# abcdeacbedccaedebcaecdebca
#       ^^^^^^^             vvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebc

# Step 8:
# abcdeacbedccaedebcaecdebcaaccdebc
#        ^^^^^^^^                  vvvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb

# Step 9:
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb
#         ^^^^^^^^^                        vvvvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde

# Step 10:
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde
#          ^^^^^^^^^^                               vvvvvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd

# Step 11:
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
#           ^^^^^^^^^^^                                       vvvvvvvvvvv
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
# Once the string is long enough to contain the password, it can be read from the string based on the 
# "Password start" and "Password length" parameters:

# Password starting at 60th letter, 8 letters long:
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
#                                                            ^^^^^^^^
# So, in this example, the password is dceacbed.

# Using the seed, password start, and password length given to you by the Elves, what is the password?

import math

with open("2026/inputs/d8.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()
    seed = lines[0].split()[1]
    # 0-indexed. -1 sets it to the right starting point
    pw_start = int(lines[1].split()[2]) - 1
    pw_len = int(lines[2].split()[2])
    seed_len = len(seed)

# extend seed to the appropriate length
def extend_seed(seed, total_length):
    ex_seed = seed
    # copy pointer
    c_pointer = 0
    # copy character count
    c_count = 1

    while len(ex_seed) < total_length:
        ex_seed += ex_seed[c_pointer: c_pointer + c_count][::-1]
        c_pointer += 1
        c_count += 1

    return ex_seed

def find_pass(ex_seed, pw_start, pw_len):
    return ex_seed[pw_start: pw_start + pw_len]

extended_seed = extend_seed(seed, pw_start + pw_len)
password = find_pass(extended_seed, pw_start, pw_len)
print("Part 1 Answer: ", password)

# --- Part Two ---
# The pass facility warden says the pass password word does not pass. 
# The Elves look worried for a moment, but then realize they forgot to tell you about a recent change to the security protocol:

# You need to add 100000000000000 to the "Password start" value.

# So, using the same example as before:

# Seed: abcde
# Password start: 60
# Password length: 8
# The actual password start value you would need to use in this example is 100000000000060. 
# After running the string extension algorithm a bit longer, you can find the correct password in 
# the extended string by looking at the 8 letters starting with the 100000000000060th letter: edebcaac.

# Add 100000000000000 to your password start. What is the new password?
p2_start = pw_start + 100000000000000

# find which step wrote position p (0-indexed, p >= seed_len) and the offset inside that step's block
def find_step(p):
    # distance past the end of the seed
    q = p - seed_len
    # largest step whose block starts at or before p. isqrt keeps it exact for huge q
    step = (1 + math.isqrt(1 + 8 * q)) // 2
    offset = q - step * (step - 1) // 2
    return step, offset

def find_source(step, offset):
    return (2 * step) - 2 - offset

password = ""

# find each character at each position in the password.
for i in range(pw_len):
    pointer = p2_start + i
    while pointer >= len(seed):
        # run the loop to find the character.
        pointer = find_source(*find_step(pointer))
    # add the character to the password
    password += seed[pointer]

print("Part 2 Answer: ", password)

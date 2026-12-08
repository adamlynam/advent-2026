import functools
import math
import sys


def parse_parameters(lines: list[str]) -> tuple[str, int, int]:
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(" start: ")[1])
    length = int(lines[2].split(" length: ")[1])
    return seed, start, length

# each iteration of the seed increasing is a triangle number so we can find which iteration a position falls in
def find_iteration(position: int, seed_length: int) -> tuple[int, int]:
    if position < seed_length:
        return (-1, position)
    position_in_generation = position - seed_length
    triangle_floor = math.floor((math.sqrt(8 * (position_in_generation) + 1) - 1) / 2) # the quadratic formula
    triangle_number = triangle_floor * (triangle_floor + 1) // 2
    position_in_iteration = position_in_generation - triangle_number
    return (triangle_floor, position_in_iteration)

def part1(lines: list[str]) -> int:
    parameters = parse_parameters(lines)

    seed = parameters[0]
    start = parameters[1] - 1 # adjust to zero based lookups for easier maths
    length = parameters[2]

    password = ""
    for position in range(start, start + length):
        lookup = position
        # keep looping till we are finding a value in the original seed
        while (lookup >= len(seed)):
            # print (lookup)
            iteration,iteration_position = find_iteration(lookup, len(seed))
            # print(iteration,iteration_position)
            if iteration < 0:
                # lookup is directly in seed now, so exit loop and just look it up
                lookup = iteration_position
            else:
                # calculate next lookup position by reversing the growth rate
                lookup = iteration * 2 - iteration_position
        # print (lookup)
        password = password + seed[lookup]
    
    return password


def part2(lines: list[str]) -> int:
    extend_start = lines.copy()
    start = int(lines[1].split(" start: ")[1])
    extend_start[1] = f"Password start: {start + 100000000000000}"
    
    return part1(extend_start)
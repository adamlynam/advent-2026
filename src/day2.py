import functools
import math
import sys

path = "roygbvroygbv"

@functools.cache
def find_distance(start: str, end: str) -> int:
    start_pos = path.index(start)
    # print (start_pos)
    return path.index(end, start_pos + 1) - start_pos


def part1(lines: list[str]) -> int:
    length = 0

    current = 'r'
    for instruction in lines[0]:
        length = length + find_distance(current, instruction)
        print (current, instruction, length)
        current = instruction

    return length

preferred_order = {
    "r": "rvbgyo",
    "o": "orvbgy",
    "y": "yorvbg",
    "g": "gyorvb",
    "b": "bgyorv",
    "v": "vbgyor",
}

def find_best(start: str, remaining: str):
    for option in preferred_order[start]:
        if option in remaining:
            return option


def part2(lines: list[str]) -> int:
    length = 0

    current = 'r'
    remaining = lines[0]
    while len(remaining) > 0:
        best = find_best(current, remaining)
        remaining = remaining.replace(best, "", 1)
        length = length + find_distance(current, best)
        current = best

    return length

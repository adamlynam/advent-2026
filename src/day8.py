import functools
import math
import sys


def parse_parameters(lines: list[str]) -> tuple[str, int, int]:
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(" start: ")[1])
    length = int(lines[2].split(" length: ")[1])
    return seed, start, length

def part1(lines: list[str]) -> int:
    parameters = parse_parameters(lines)

    seed = parameters[0]
    iteration = 0
    while len(seed) < parameters[1] + parameters[2]:
        seed = seed + seed[iteration:iteration + iteration + 1][::-1]
        iteration = iteration + 1

    return seed[parameters[1] - 1:parameters[1] - 1 + parameters[2]]


def part2(lines: list[str]) -> int:
    for line in lines:
        print(line)

    return 0
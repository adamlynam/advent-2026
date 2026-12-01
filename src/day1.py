import functools
import math
import sys


def sorted_crates(lines):
    counts = dict()
    for line in lines:
        if line in counts:
            counts[line] = counts[line] + 1
        else:
            counts[line] = 1

    return sorted(counts.items(), key=lambda item: item[1], reverse=True)

def part1(lines: list[str]) -> int:
    crates = sorted_crates(lines)

    return int(crates[0][0]) * int(crates[1][0]) * int(crates[2][0])


def part2(lines: list[str]) -> int:
    crates = sorted_crates(lines)

    return int(crates[-1][0]) * int(crates[-2][0]) * int(crates[-3][0])

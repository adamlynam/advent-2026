import functools
import math
import sys


def sorted_crates(lines):
    counts = dict()
    for crate in [int(line) for line in lines]:
        if crate in counts:
            counts[crate] = counts[crate] + 1
        else:
            counts[crate] = 1

    return sorted(counts.items(), key=lambda item: item[1], reverse=True)

def part1(lines: list[str]) -> int:
    crates = sorted_crates(lines)

    return crates[0][0] * crates[1][0] * crates[2][0]


def part2(lines: list[str]) -> int:
    crates = sorted_crates(lines)

    return crates[-1][0] * crates[-2][0] * crates[-3][0]

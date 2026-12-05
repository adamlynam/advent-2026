import functools
import itertools
import math
import sys

def unique_letters(line: str) -> list[str]:
    unique = set(line)
    if "?" in unique:
        unique.remove("?")
    return unique

def evaluate_prefix(prefix: str, line: str) -> bool:
    # print (f"checking: {prefix}")
    for x in range(len(prefix)):
        if line[x] != "?" and line[x] != prefix[x]:
            return False

    return True

def evaluate_pattern(pattern: str, line: str) -> bool:
    for x in range(len(line)):
        if line[x] != "?" and line[x] != pattern[(x % len(pattern))]:
            # print (pattern, line[x])
            return False

    return True

def required_instructions(line: str) -> int:
    valid_prefixes = ["r","o","y","g","b","v"]
    
    for x in range(1, len(line) + 1):
        # print (f"{x} length instructions being checked for {len(valid_prefixes)} prefixes")
        new_prefixes = []
        for pattern in valid_prefixes:
            if evaluate_pattern(pattern, line):
                return len(pattern)
            elif evaluate_prefix(pattern, line):
                for next in ["r","o","y","g","b","v"]:
                    if line[x] == "?" or line[x] == next:
                        new_prefixes.append(pattern + next)
        valid_prefixes = new_prefixes

    return -1

def part1(lines: list[str]) -> int:
    instructions = 0

    for line in lines:
        instructions = instructions + required_instructions(line)

    return instructions


def part2(lines: list[str]) -> int:
    return part1(["".join(lines)])

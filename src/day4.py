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

def fix_pattern(pattern: str, line: str):
    for x in range(len(line)):
        pattern_index = (x % len(pattern))
        if line[x] != "?" and line[x] != pattern[pattern_index]:
            if pattern[pattern_index] != "?":
                return pattern
            else:
                return pattern[:pattern_index] + line[x] + pattern[pattern_index + 1:]

    return pattern

def required_instructions(line: str) -> int:
    shortest_pattern = line

    for i in range(len(line) - 1, 0, -1):
        proposed_pattern = line[:i]
        print (i)
        # print ("proposed", proposed_pattern)

        if evaluate_pattern(proposed_pattern, line):
            shortest_pattern = proposed_pattern
            print ("found new shortest", i)
        else:
            fixed_pattern = fix_pattern(proposed_pattern, line)
            while (proposed_pattern != fixed_pattern):
                # print ("fixed", fixed_pattern)
                proposed_pattern = fixed_pattern
                if evaluate_pattern(proposed_pattern, line):
                    print ("found new shortest", i)
                    shortest_pattern = proposed_pattern
                fixed_pattern = fix_pattern(proposed_pattern, line)

        # print ("short", shortest_pattern)

    return len(shortest_pattern)

def part1(lines: list[str]) -> int:
    instructions = 0

    for line in lines:
        instructions = instructions + required_instructions(line)

    return instructions


def part2(lines: list[str]) -> int:
    return part1(["".join(lines)])

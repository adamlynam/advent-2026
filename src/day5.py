import functools
import itertools
import math
import sys

sys.setrecursionlimit(10**6)

def parse_buttons(line: str) -> list[str]:
    return line[1:-1].split("] [")

def evaluate(value: int, buttons: list[str]) -> int:
    for button in buttons:
        safety_value = value

        if button == "bksp":
            value = value // 10
        elif button == "oct":
            value = int(oct(value)[2:])
        elif "*" in button:
            value = value * int(button.replace("*", ""))
        elif "/" in button:
            value = math.floor(value / int(button.replace("/", "")))
        elif "-" in button:
            matches = button.split("->")
            a = matches[0]
            b = matches[1]
            value = int(str(value).replace(a, b))
        else:
            value = value * 10 + int(button)

        if value > 9999:
            value = safety_value

    return value

def part1(lines: list[str]) -> int:
    buttons = parse_buttons(lines[0])
    combinations = list(itertools.product(buttons, repeat=1)) + list(itertools.product(buttons, repeat=2)) + list(itertools.product(buttons, repeat=3))
    evaluated = set(map(lambda combination: evaluate(0, combination), combinations))

    return sum(evaluated)

def press_buttons(value: int, seen_numbers: set, buttons: list[str]) -> set:
    # print (value, sorted(list(seen_numbers)))
    if value in seen_numbers:
        return seen_numbers
    if value > 9999:
        # safety exit
        return seen_numbers

    seen_numbers.add(value)

    for button in buttons:
        seen_numbers = seen_numbers.union(press_buttons(evaluate(value, [button]), seen_numbers, buttons))

    return seen_numbers

def part2(lines: list[str]) -> int:
    buttons = parse_buttons(lines[0])
    seen_numbers = set()

    seen_numbers = press_buttons(0, seen_numbers, buttons)

    return sum(seen_numbers)

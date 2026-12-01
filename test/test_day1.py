from day1 import part1, part2

example1: str = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

example2: str = """"""


def test_part1_example():
    lines = example1.split("\n")
    assert part1(lines) == 186276


def test_part1_real_input():
    f = open("input/day1.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part1(lines) == 329571312


def test_part2_example():
    lines = example1.split("\n")
    assert part2(lines) == 193050


def test_part2_real_input():
    f = open("input/day1.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part2(lines) == 158870400

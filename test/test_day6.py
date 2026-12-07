from day6 import part1, part2

example1: str = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""


def test_part1_example():
    lines = example1.split("\n")
    assert part1(lines) == 6


def test_part1_real_input():
    f = open("input/day6.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part1(lines) == 600


def test_part2_example():
    lines = example1.split("\n")
    assert part2(lines, 11, 20, 10, 22, 12, 20, 7) == (12,22)


def test_part2_real_input():
    f = open("input/day6.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part2(lines, 47, 30, 29, 59, 56, 35, 2026) == (44,52)
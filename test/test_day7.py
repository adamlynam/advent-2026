from day7 import part1, part2

example1: str = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

example2: str = """A is at 0,0
A is between SHOVEL and X
SHOVEL is 10,10 from X"""


def test_part1_example():
    lines = example1.split("\n")
    assert part1(lines) == (10185,13797)


def test_part1_real_input():
    f = open("input/day7.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part1(lines) == (13254, 10308)

def test_part2_example():
    lines = example2.split("\n")
    assert part2(lines) == (123,123)

def test_part2_real_input():
    f = open("input/day7.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part2(lines) == 999

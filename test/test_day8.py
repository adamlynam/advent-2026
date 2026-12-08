from day8 import part1, part2

example1: str = """Seed: abcde
Password start: 60
Password length: 8"""

example2: str = """example"""


def test_part1_example():
    lines = example1.split("\n")
    assert part1(lines) == "dceacbed"


def test_part1_real_input():
    f = open("input/day8.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part1(lines) == "dctjhkfcdrjhdctj"


def test_part2_example():
    lines = example2.split("\n")
    assert part2(lines) == 999


def test_part2_real_input():
    f = open("input/day8.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part2(lines) == 999

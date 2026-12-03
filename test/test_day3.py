from day3 import part1, part2

example1: str = """#.#.#
.....
#.#.#
.....
#.#.#"""

example2: str = """#####
#####
#####
#####
#####"""

example3: str = """#.###
.##.#
##.##
.#.#.
.##.#"""

example4: str = """#######
#######
#######
#######
#######
#######
#######"""

example5: str = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""

example6: str = """....#..
.......
#......
.......
......#
.......
..#...."""


def test_part1_example():
    lines = example1.split("\n")
    assert part1(lines) == 5

def test_part1_example2():
    lines = example2.split("\n")
    assert part1(lines) == 30

def test_part1_real_input():
    f = open("input/day3.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part1(lines) == 352

def test_part2_example():
    lines = example3.split("\n")
    assert part2(lines) == 5

def test_part2_example2():
    lines = example4.split("\n")
    assert part2(lines) == 196

def test_part2_example3():
    lines = example5.split("\n")
    assert part2(lines) == 6

def test_part2_example4():
    lines = example6.split("\n")
    assert part2(lines) == 1

def test_part2_real_input():
    f = open("input/day3.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part2(lines) == 1794

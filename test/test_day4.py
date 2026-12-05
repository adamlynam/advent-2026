from day4 import part1, part2

example1: str = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

example2: str = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""


def test_part1_example():
    lines = example1.split("\n")
    assert part1(lines) == 16

def test_part1_example_rgb():
    assert part1(["rgbrgbrgbr"]) == 3

def test_part1_example_vr():
    assert part1(["?rv"]) == 2

def test_part1_example_ovyvo():
    assert part1(["o??v???y"]) == 5

def test_part1_example_bvbg():
    assert part1(["??bg?v??"]) == 4

def test_part1_example_b():
    assert part1(["??b?????"]) == 1

def test_part1_example_any():
    assert part1(["???"]) == 1


def test_part1_real_input():
    f = open("input/day4.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part1(lines) == 7971


def test_part2_example_rrovbrgogryybvro():
    lines = example2.split("\n")
    assert part2(lines) == 16


def test_part2_real_input():
    f = open("input/day4.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part2(lines) == 1655

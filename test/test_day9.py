from day9 import part1, part2

example1: str = """F-7
|#|
L-J"""

example2: str = """...#..
......
F...F.
L..7..
......
...#.."""

example3: str = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""


def test_part1_example():
    lines = example1.split("\n")
    assert part1(lines) == 50104


def test_part1_example2():
    lines = example2.split("\n")
    assert part1(lines) == 290521


def test_part1_example3():
    lines = example3.split("\n")
    assert part1(lines) == 1853455


def test_part1_real_input():
    f = open("input/day9.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part1(lines) == 7959231091


def test_part2_real_input():
    f = open("input/day9.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part2(lines) == 999

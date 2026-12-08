from day8 import part1, part2, find_iteration

example1: str = """Seed: abcde
Password start: 60
Password length: 8"""


def test_part1_example():
    lines = example1.split("\n")
    assert part1(lines) == "dceacbed"


def test_part1_real_input():
    f = open("input/day8.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part1(lines) == "dctjhkfcdrjhdctj"


def test_part2_iteration_tuning():
    assert find_iteration(2, 5) == (-1, 2)
    assert find_iteration(5, 5) == (0, 0)
    assert find_iteration(6, 5) == (1, 0)
    assert find_iteration(7, 5) == (1, 1)
    assert find_iteration(20, 5) == (5, 0)
    assert find_iteration(59, 5) == (9, 9)
    assert find_iteration(60, 5) == (10, 0)


def test_part2_example():
    lines = example1.split("\n")
    assert part2(lines) == "edebcaac"


def test_part2_real_input():
    f = open("input/day8.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part2(lines) == "kfcthjrdkfcchkfc"

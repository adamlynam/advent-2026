from day5 import part1, part2, evaluate

example1: str = """[9] [*9] [/2] [1->9] [oct] [bksp]"""


def test_part1_example():
    lines = example1.split("\n")
    assert part1(lines) == 4268

def test_part1_bksp_26():
    assert evaluate(26, ["bksp"]) == 2

def test_part1_bksp_2():
    assert evaluate(2, ["bksp"]) == 0

def test_part1_bksp_0():
    assert evaluate(0, ["bksp"]) == 0

def test_part1_oct():
    assert evaluate(123, ["oct"]) == 173

def test_part1_oct2():
    assert evaluate(173, ["oct"]) == 255

def test_part1_multi_0():
    assert evaluate(0, ["*11"]) == 0

def test_part1_multi_1353():
    assert evaluate(123, ["*11"]) == 1353

def test_part1_div_16():
    assert evaluate(118, ["/7"]) == 16

def test_part1_div_2():
    assert evaluate(16, ["/7"]) == 2

def test_part1_replace_1_8():
    assert evaluate(101, ["1->8"]) == 808

def test_part1_press_3():
    assert evaluate(0, ["3"]) == 3

def test_part1_press_33():
    assert evaluate(3, ["3"]) == 33


def test_part1_real_input():
    f = open("input/day5.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part1(lines) == 24342


def test_part2_example():
    lines = example1.split("\n")
    assert part2(lines) == 35332647


def test_part2_real_input():
    f = open("input/day5.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part2(lines) == 38080805

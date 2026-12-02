from day2 import part1, part2, find_distance


def test_part1_example():
    lines = "roygbv".split("\n")
    assert part1(lines) == 11


def test_part1_example2():
    lines = "vbgyor".split("\n")
    assert part1(lines) == 30


def test_part1_example3():
    lines = "vvvvvv".split("\n")
    assert part1(lines) == 35

def test_find_distance_rr():
    assert find_distance("r", "r") == 6

def test_find_distance_ro():
    assert find_distance("r", "o") == 1

def test_find_distance_ry():
    assert find_distance("r", "y") == 2

def test_find_distance_rg():
    assert find_distance("r", "g") == 3

def test_find_distance_rb():
    assert find_distance("r", "b") == 4

def test_find_distance_rv():
    assert find_distance("r", "v") == 5

def test_find_distance_vr():
    assert find_distance("v", "r") == 1

def test_find_distance_vo():
    assert find_distance("v", "o") == 2

def test_find_distance_vy():
    assert find_distance("v", "y") == 3

def test_find_distance_vg():
    assert find_distance("v", "g") == 4

def test_find_distance_vb():
    assert find_distance("v", "b") == 5

def test_find_distance_vv():
    assert find_distance("v", "v") == 6

def test_part1_real_input():
    f = open("input/day2.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part1(lines) == 3582


def test_part2_example():
    lines = "rybryb".split("\n")
    assert part2(lines) == 32

def test_part2_example():
    lines = "vrvbvg".split("\n")
    assert part2(lines) == 33

def test_part2_example():
    lines = "groovyyoyo".split("\n")
    assert part2(lines) == 55

def test_part2_example():
    lines = "roygbvroygbvroygbv".split("\n")
    assert part2(lines) == 103


def test_part2_real_input():
    f = open("input/day2.txt", "r")
    lines = list(map(lambda line: line.replace("\n", ""), f.readlines()))
    assert part2(lines) == 5695

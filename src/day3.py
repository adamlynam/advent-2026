import functools
import math
import sys

def find_squares(x: int, y: int, lines: list[str]):
    squares = set()

    for top_right_x in range(x + 1, len(lines)):
        if lines[top_right_x][y] == "#":
            for bottom_right_y in range(y + 1, len(lines[0])):
                if lines[top_right_x][bottom_right_y] == "#" and lines[x][bottom_right_y] == "#" and x - top_right_x == y - bottom_right_y:
                    squares.add(f"{x},{y}-{top_right_x},{bottom_right_y}")

    return squares

def part1(lines: list[str]) -> int:
    unique_squares = set()

    for x in range(len(lines)):
        for y in range(len(lines[0])):
            # print (lines[x][y])
            if lines[x][y] == "#":
                unique_squares = unique_squares.union(find_squares(x, y, lines))

    # print(unique_squares)
    return len(unique_squares)

def find_wiggly_squares(x: int, y: int, lines: list[str]):
    squares = set()

    for top_right_x in range(x + 1, len(lines)):
        for top_right_y in range(0, len(lines[0])):
            if lines[top_right_x][top_right_y] == "#":
                move_x = top_right_x - x
                move_y = top_right_y - y
                for bottom_right_x,bottom_right_y,bottom_left_x,bottom_left_y in [
                        (top_right_x + move_y, top_right_y - move_x, x + move_y, y - move_x),
                        (top_right_x - move_y, top_right_y + move_x, x - move_y, y + move_x),
                    ]:
                    # print ("topleft",x, y)
                    # print ("topright",top_right_x, top_right_y)
                    # print ("bottomright",bottom_right_x, bottom_right_y)
                    # print ("bottomleft",bottom_left_x, bottom_left_y)
                    if bottom_right_x >= 0 and bottom_right_x < len(lines) and bottom_right_y >= 0 and bottom_right_y < len(lines[0]) and lines[bottom_right_x][bottom_right_y] == "#":
                        if bottom_left_x >= 0 and bottom_left_x < len(lines) and bottom_left_y >= 0 and bottom_left_y < len(lines[0]) and lines[bottom_left_x][bottom_left_y] == "#":
                            # print ("===add===")
                            squares.add(frozenset({(x, y), (top_right_x, top_right_y), (bottom_right_x, bottom_right_y), (bottom_left_x, bottom_left_y)}))

    return squares

def part2(lines: list[str]) -> int:
    unique_squares = set()

    for x in range(len(lines)):
        for y in range(len(lines[0])):
            # print (lines[x][y])
            if lines[x][y] == "#":
                unique_squares = unique_squares.union(find_wiggly_squares(x, y, lines))

    # print(unique_squares)
    return len(unique_squares)


import functools
import math
import sys

def open_from_right(trace: str) -> bool:
    match trace:
        case "-":
            return True
        case "F":
            return True
        case "L":
            return True
        case _:
            return False

def open_from_left(trace: str) -> bool:
    match trace:
        case "-":
            return True
        case "7":
            return True
        case "J":
            return True
        case _:
            return False

def open_from_top(trace: str) -> bool:
    match trace:
        case "|":
            return True
        case "L":
            return True
        case "J":
            return True
        case _:
            return False

def open_from_bottom(trace: str) -> bool:
    match trace:
        case "|":
            return True
        case "F":
            return True
        case "7":
            return True
        case _:
            return False

def closed_from_right(trace: str) -> bool:
    match trace:
        case "#":
            return True
        case "|":
            return True
        case "7":
            return True
        case "J":
            return True
        case _:
            return False

def closed_from_left(trace: str) -> bool:
    match trace:
        case "#":
            return True
        case "|":
            return True
        case "F":
            return True
        case "L":
            return True
        case _:
            return False

def closed_from_top(trace: str) -> bool:
    match trace:
        case "#":
            return True
        case "-":
            return True
        case "F":
            return True
        case "7":
            return True
        case _:
            return False

def closed_from_bottom(trace: str) -> bool:
    match trace:
        case "#":
            return True
        case "-":
            return True
        case "L":
            return True
        case "J":
            return True
        case _:
            return False

def fix_board(board: list[str]) -> tuple[list[str], bool]:
    new_board = []
    fixed_board = False
    for y in range(len(board)):
        new_row = ""
        for x in range(len(board[0])):
            if board[y][x] == ".":
                # try fix
                if (
                        (x - 1 >= 0 and open_from_right(board[y][x - 1]) and
                        x + 1 < len(board[0]) and open_from_left(board[y][x + 1])) or
                        ((y + 1 >= len(board) or closed_from_top(board[y + 1][x])) and
                        (y - 1 < 0 or closed_from_bottom(board[y - 1][x])))
                    ):
                    new_row = new_row + "-"
                    fixed_board = True
                elif (
                        (y - 1 >= 0 and open_from_bottom(board[y - 1][x]) and
                        y + 1 < len(board) and open_from_top(board[y + 1][x])) or
                        ((x + 1 >= len(board[0]) or closed_from_left(board[y][x + 1])) and
                        (x - 1 < 0 or closed_from_right(board[y][x - 1])))
                    ):
                    new_row = new_row + "|"
                    fixed_board = True
                elif (
                        (y + 1 < len(board) and open_from_top(board[y + 1][x]) and
                        x + 1 < len(board[0]) and open_from_left(board[y][x + 1])) or
                        ((x - 1 < 0 or closed_from_right(board[y][x - 1])) and
                        (y - 1 < 0 or closed_from_bottom(board[y - 1][x])))
                    ):
                    new_row = new_row + "F"
                    fixed_board = True
                elif (
                        (y + 1 < len(board) and open_from_top(board[y + 1][x]) and
                        x - 1 >= 0 and open_from_right(board[y][x - 1])) or
                        (x + 1 >= len(board[0]) or closed_from_left(board[y][x + 1])) and
                        (y - 1 < 0 or closed_from_bottom(board[y - 1][x]))
                    ):
                    new_row = new_row + "7"
                    fixed_board = True
                elif (
                        (y - 1 >= 0 and open_from_bottom(board[y - 1][x]) and
                        x + 1 < len(board[0]) and open_from_left(board[y][x + 1])) or
                        (x - 1 < 0 or closed_from_right(board[y][x - 1])) and 
                        (y + 1 >= len(board) or closed_from_top(board[y + 1][x]))
                    ):
                    new_row = new_row + "L"
                    fixed_board = True
                elif (
                        (y - 1 >= 0 and open_from_bottom(board[y - 1][x]) and
                        x - 1 >= 0 and open_from_right(board[y][x - 1])) or
                        (x + 1 >= len(board[0]) or closed_from_left(board[y][x + 1])) and
                        (y + 1 >= len(board) or closed_from_top(board[y + 1][x]))
                    ):
                    new_row = new_row + "J"
                    fixed_board = True
                else:
                    # leave it
                    new_row = new_row + board[y][x]
            else:
                # leave it
                new_row = new_row + board[y][x]
        new_board.append(new_row)

    return (new_board, fixed_board)

def trace_factor(trace: str) -> int:
    match trace:
        case "|":
            return 2
        case "-":
            return 3
        case "F":
            return 5
        case "7":
            return 7
        case "L":
            return 11
        case "J":
            return 13
        case _:
            return 0

def print_time(board: list[str]) -> int:
    print_time = 0

    for y in range(len(board)):
        for x in range(len(board[0])):
            position_factor = 1 + y + x * 1000
            # print (position_factor)
            print_time = print_time + position_factor * trace_factor(board[y][x])

    return print_time

def part1(lines: list[str]) -> int:
    board,fixed = fix_board(lines)
    while (fixed):
        board,fixed = fix_board(board)

    # for line in board:
    #     print(line)
    return print_time(board)


def part2(lines: list[str]) -> int:
    for line in lines:
        print(line)

    return 0

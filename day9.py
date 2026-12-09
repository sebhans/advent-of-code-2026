#!/usr/bin/python3
import sys
from aoc_utils import slurp, parse_map

def infer_traces(grid: list[list[str]]) -> bool:
    def at(row: int, col: int) -> str:
        if row < 0 or row >= len(grid):
            return "#"
        if col < 0 or col >= len(grid[row]):
            return "#"
        return grid[row][col]

    def infer_trace(grid: list[list[str]], row: int, col: int) -> bool:
        if at(row, col) != ".":
            return False

        def connects_upwards() -> bool:
            return at(row - 1, col) in {"|", "F", "7"}

        def connects_downwards() -> bool:
            return at(row + 1, col) in {"|", "J", "L"}

        def connects_leftwards() -> bool:
            return at(row, col - 1) in {"-", "F", "L"}

        def connects_rightwards() -> bool:
            return at(row, col + 1) in {"-", "7", "J"}

        def blocked_upwards() -> bool:
            return at(row - 1, col) in {"#", "-", "J", "L"}

        def blocked_downwards() -> bool:
            return at(row + 1, col) in {"#", "-", "F", "7"}

        def blocked_leftwards() -> bool:
            return at(row, col - 1) in {"#", "|", "7", "J"}

        def blocked_rightwards() -> bool:
            return at(row, col + 1) in {"#", "|", "F", "L"}

        free_up = connects_upwards()
        free_down = connects_downwards()
        free_left = connects_leftwards()
        free_right = connects_rightwards()
        blocked_up = blocked_upwards()
        blocked_down = blocked_downwards()
        blocked_left = blocked_leftwards()
        blocked_right = blocked_rightwards()

        if free_left and free_right or blocked_up and blocked_down:
            grid[row][col] = "-"
            return True
        if free_right and free_down or blocked_up and blocked_left:
            grid[row][col] = "F"
            return True
        if free_left and free_down or blocked_up and blocked_right:
            grid[row][col] = "7"
            return True
        if free_left and free_up or blocked_down and blocked_right:
            grid[row][col] = "J"
            return True
        if free_right and free_up or blocked_down and blocked_left:
            grid[row][col] = "L"
            return True
        if free_up and free_down or blocked_left and blocked_right:
            grid[row][col] = "|"
            return True
        return False

    inferred_something = False
    for row in range(0, len(grid)):
        for col in range(0, len(grid[row])):
            if infer_trace(grid, row, col):
                inferred_something = True

    return inferred_something

base_print_time = {
        ".": 0,
        "#": 0,
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
        }

def print_time(grid: list[list[str]]) -> int:
    t = 0
    for row in range(0, len(grid)):
        for col in range(0, len(grid[row])):
            t += (1 + row + 1000 * col) * base_print_time[grid[row][col]]
    return t

def solve1(input: list[str]) -> int:
    grid = parse_map(input)
    while infer_traces(grid):
        pass
    return print_time(grid)

input = slurp(sys.argv[1])
print(str(solve1(input)))

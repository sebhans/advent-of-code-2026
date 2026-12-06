#!/usr/bin/python3
import sys
import re
from aoc_utils import slurp

def add_connection(grid: dict[int, set[int]], left: int, right: int) -> None:
    if left in grid:
        grid[left].add(right)
    else:
        grid[left] = {right}

def parse_grid(input: list[str]) -> dict[int, set[int]]:
    instruction_pattern = re.compile("([0-9]+)-([0-9,]+)")
    grid: dict[int, set[int]] = {}
    for line in input:
        instruction = instruction_pattern.match(line)
        if instruction is not None:
            left_light = int(instruction.group(1))
            for right_light in instruction.group(2).split(","):
                add_connection(grid, left_light, int(right_light))
                add_connection(grid, int(right_light), left_light)
    return grid

def go_down_right(grid: dict[int, set[int]], current: int, seen: set[int], diagonal: list[int]) -> int:
    down_and_right = [light for light in grid[current] if light not in seen]
    down_right = grid[down_and_right[0]] & grid[down_and_right[1]]
    down_right.remove(current)
    seen.update(down_and_right, down_right)
    down_right_light = down_right.pop()
    diagonal.append(down_right_light)
    return down_right_light

def find_middle(grid: dict[int, set[int]]) -> int:
    top_left = [light for light in grid.keys() if len(grid[light]) == 2][0]
    seen = {top_left}
    diagonal = [top_left]
    current_light = top_left
    while True:
        next_light = go_down_right(grid, current_light, seen, diagonal)
        if len(grid[next_light]) == 2:
            return diagonal[len(diagonal) // 2]
        current_light = next_light

def solve1(input: list[str]) -> int:
    grid = parse_grid(input)
    return find_middle(grid)

input = slurp(sys.argv[1])
print(solve1(input))

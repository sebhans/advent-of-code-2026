#!/usr/bin/python3
import sys
from pprint import pprint
from functools import reduce
from aoc_utils import slurp, parse_map

def solve1(input: list[str]) -> int:
    forest = parse_map(input)
    def is_tree(x: int, y: int) -> bool:
        return y < len(forest) and x < len(forest[y]) and forest[y][x] == "#"
    n = 0
    for y in range(0, len(forest) - 1):
        for x in range(0, len(forest) - 1):
            if is_tree(x, y):
                for x2 in range(x + 1, len(forest)):
                    if (is_tree(x2, y) and
                        is_tree(x, y + x2 - x) and
                        is_tree(x2, y + x2 - x)):
                        n += 1
    return n

def solve2(input: list[str]) -> int:
    forest = parse_map(input)
    def is_tree(x: int, y: int) -> bool:
        return (y>= 0 and
                x >= 0 and
                y < len(forest) and
                x < len(forest[y]) and
                forest[y][x] == "#")
    n = 0
    for y in range(0, len(forest) - 1):
        for x in range(0, len(forest) - 1):
            if is_tree(x, y):
                for x2 in range(x + 1, len(forest)):
                    for y2 in range(y, len(forest)):
                        if is_tree(x2, y2):
                            dx = x2 - x
                            dy = y2 - y
                            if (is_tree(x - dy, y + dx) and
                                is_tree(x2 - dy, y2 + dx)):
                                n += 1
    return n

input = slurp(sys.argv[1])
print(solve1(input))
print(solve2(input))

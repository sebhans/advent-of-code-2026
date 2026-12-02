#!/usr/bin/python3
import sys
from pprint import pprint
from aoc_utils import slurp
from functools import reduce

distance = {
        ("r", "r"): 6,
        ("r", "o"): 1,
        ("r", "y"): 2,
        ("r", "g"): 3,
        ("r", "b"): 4,
        ("r", "v"): 5,
        ("o", "r"): 5,
        ("o", "o"): 6,
        ("o", "y"): 1,
        ("o", "g"): 2,
        ("o", "b"): 3,
        ("o", "v"): 4,
        ("y", "r"): 4,
        ("y", "o"): 5,
        ("y", "y"): 6,
        ("y", "g"): 1,
        ("y", "b"): 2,
        ("y", "v"): 3,
        ("g", "r"): 3,
        ("g", "o"): 4,
        ("g", "y"): 5,
        ("g", "g"): 6,
        ("g", "b"): 1,
        ("g", "v"): 2,
        ("b", "r"): 2,
        ("b", "o"): 3,
        ("b", "y"): 4,
        ("b", "g"): 5,
        ("b", "b"): 6,
        ("b", "v"): 1,
        ("v", "r"): 1,
        ("v", "o"): 2,
        ("v", "y"): 3,
        ("v", "g"): 4,
        ("v", "b"): 5,
        ("v", "v"): 6
}


def solve1(input: str) -> int:
    return reduce(lambda acc, instruction:
                  (acc[0] + distance[(acc[1], instruction)], instruction),
                  list(input), (0, "r"))[0]

def optimize(input: str) -> str:
    freq = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    for instruction in input:
        freq[instruction] += 1
    return ("r" * freq["r"] +
            "v" * freq["v"] +
            "b" * freq["b"] +
            "g" * freq["g"] +
            "y" * freq["y"] +
            "o" * freq["o"])

def solve2(input: str) -> int:
    return solve1(optimize(input))

input = slurp(sys.argv[1])[0].rstrip("\n")
print(solve1(input))
print(solve2(input))

#!/usr/bin/python3
import sys
from typing import Generator
from aoc_utils import slurp

def parse(input: list[str]) -> tuple[str, int, int]:
    return input[0].split(": ")[1], int(input[1].split(": ")[1]), int(input[2].split(": ")[1])

def extend_seed(seed: str) -> Generator[str]:
    step = 1
    while True:
        seed = seed + seed[step-1:step*2-1:][::-1]
        step += 1
        yield seed

def solve1(input: list[str]) -> str:
    seed, start, length = parse(input)
    for s in extend_seed(seed):
        if len(s) >= start + length:
            return s[start-1:start+length-1]
    raise OverflowError("should never get here")

input = slurp(sys.argv[1])
print(solve1(input))

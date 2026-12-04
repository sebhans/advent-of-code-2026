#!/usr/bin/python3
import sys
import re
from pprint import pprint
from aoc_utils import slurp

instructions = ["r", "o", "y", "g", "b", "v"]

def generate_instructions(max_length: int, acc: list[str]) -> list[str]:
    if max_length <= 1:
        return acc
    return generate_instructions(max_length - 1,
                                 (acc + [prefix + instruction
                                         for prefix in acc
                                         for instruction in instructions]))

possible_instructions = generate_instructions(9, instructions)

def to_re(barcode: str) -> re.Pattern[str]:
    return re.compile(barcode.replace('?', '.').rstrip("\n"))

def minimal_instructions(barcode: re.Pattern[str], barcode_length: int) -> str:
    for i in possible_instructions:
        repi = i * (barcode_length // len(i) + 1)
        if barcode.match(repi):
            return i
    return ''

def solve1(input: list[str]) -> int:
    n = 0
    for barcode in input:
        m = minimal_instructions(to_re(barcode), len(barcode))
        n += len(m)
    return n

input = slurp(sys.argv[1])
print(solve1(input))

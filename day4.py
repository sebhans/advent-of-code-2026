#!/usr/bin/python3
import sys
import re
from typing import Iterable
from pprint import pprint
from aoc_utils import slurp

def fold_instruction(a: str, b: str) -> str:
    if a == "?": return b
    if b == "?": return a
    if a == b: return a
    raise ValueError("no match")

def fold(chunk_size: int, barcode: str) -> str | None:
    if len(barcode) % chunk_size > 0:
        barcode += "?" * (chunk_size - len(barcode) % chunk_size)
    codes = list(barcode)
    instructions = ["?"] * chunk_size
    try:
        for chunk in [codes[i:i+chunk_size] for i in range(0, len(codes), chunk_size)]:
            instructions = [fold_instruction(pair[0], pair[1]) for pair in zip(instructions, chunk)]
        return "".join(instructions)
    except ValueError:
        return None

def minimal_instructions(barcode: str) -> str:
    for l in range(1, len(barcode) + 1):
        instructions = fold(l, barcode)
        if instructions is not None:
            return instructions
    raise ValueError("impossible barcode")

def solve1(input: list[str]) -> int:
    n = 0
    for barcode in input:
        n += len(minimal_instructions(barcode.rstrip("\n")))
    return n

def solve2(input: list[str]) -> int:
    return len(minimal_instructions("".join([barcode.rstrip("\n") for barcode in input])))

input = slurp(sys.argv[1])
print(solve1(input))
print(solve2(input))

#!/usr/bin/python3
import sys
import re
from aoc_utils import slurp

class Instruction:
    def __init__(self, location: str):
        self.location = location

    def follow(self, instructions: dict[str, Instruction]) -> tuple[int, int]:
        return 0, 0

class AtInstruction(Instruction):
    def __init__(self, location: str, x: int, y: int):
        super().__init__(location)
        self.x = x
        self.y = y

    def follow(self, instructions: dict[str, Instruction]) -> tuple[int, int]:
        return self.x, self.y

class FromInstruction(Instruction):
    def __init__(self, location: str, dx: int, dy: int, ref: str):
        super().__init__(location)
        self.dx = dx
        self.dy = dy
        self.ref = ref

    def follow(self, instructions: dict[str, Instruction]) -> tuple[int, int]:
        rx, ry = instructions[self.ref].follow(instructions)
        return rx + self.dx, ry + self.dy

class BetweenInstruction(Instruction):
    def __init__(self, location: str, ref1: str, ref2: str):
        super().__init__(location)
        self.ref1 = ref1
        self.ref2 = ref2

    def follow(self, instructions: dict[str, Instruction]) -> tuple[int, int]:
        x1, y1 = instructions[self.ref1].follow(instructions)
        x2, y2 = instructions[self.ref2].follow(instructions)
        return (x1 + x2) // 2, (y1 + y2) // 2

at_instruction_pattern = re.compile("(\\w+) is at ([0-9-]+),([0-9-]+)")
from_instruction_pattern = re.compile("(\\w+) is ([0-9+-]+),([0-9+-]+) from (\\w+)")
between_instruction_pattern = re.compile("(\\w+) is between (\\w+) and (\\w+)")

def parse_instruction(instruction: str) -> Instruction:
    match = at_instruction_pattern.match(instruction)
    if match:
        return AtInstruction(match.group(1), int(match.group(2)), int(match.group(3)))
    match = from_instruction_pattern.match(instruction)
    if match:
        return FromInstruction(match.group(1), int(match.group(2)),
                               int(match.group(3)), match.group(4))
    match = between_instruction_pattern.match(instruction)
    if match:
        return BetweenInstruction(match.group(1), match.group(2), match.group(3))
    raise ValueError("unknown instruction: " + instruction)

def solve1(input: list[str]) -> str:
    instructions: dict[str,Instruction] = {}
    for instruction in [parse_instruction(line) for line in input]:
        instructions[instruction.location] = instruction
    x, y = instructions["SHOVEL"].follow(instructions)
    return str(x) + "," + str(y)

input = slurp(sys.argv[1])
print(solve1(input))

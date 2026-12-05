#!/usr/bin/python3
import sys
from typing import Callable
from pprint import pprint
from aoc_utils import slurp

def append_button(label: str) -> Callable[[int], int]:
    addend = int(label)
    return lambda value: value * 10 + addend

def multiply_button(label: str) -> Callable[[int], int]:
    factor = int(label[1:])
    return lambda value: value * factor

def divide_button(label: str) -> Callable[[int], int]:
    divisor = int(label[1:])
    return lambda value: value // divisor

def replace_button(label: str) -> Callable[[int], int]:
    old = label[0]
    new = label[3]
    return lambda value: int(str(value).replace(old, new))

def oct_button() -> Callable[[int], int]:
    return lambda value: int(format(value, "o"))

def bksp_button() -> Callable[[int], int]:
    return lambda value: value // 10

def button_with_label(label: str) -> Callable[[int], int]:
    if label == "bksp":
        return bksp_button()
    elif label == "oct":
        return oct_button()
    elif len(label) > 3:
        return replace_button(label)
    elif label[0] == "/":
        return divide_button(label)
    elif label[0] == "*":
        return multiply_button(label)
    else:
        return append_button(label)

def press(button: Callable[[int], int], numbers: set[int]) -> set[int]:
    return {button(n) for n in numbers}

def solve1(input: str) -> int:
    buttons = [button_with_label(b.lstrip("[").rstrip("]")) for b in input.split(" ")]
    numbers = {0}
    for i in range(0, 3):
        new_numbers: set[int] = set()
        for button in buttons:
            new_numbers |= press(button, numbers)
        numbers |= new_numbers
    return sum(numbers)

input = slurp(sys.argv[1])[0]
print(solve1(input))

#!/usr/bin/python3
import sys
from pprint import pprint
from aoc_utils import slurp

def sorted_by_freq(input: list[str]) -> list[int]:
    id_freqs: dict[int, int] = {}
    for id in [int(id) for id in input]:
        if id in id_freqs:
            id_freqs[id] += 1
        else:
            id_freqs[id] = 1
    return sorted(id_freqs.keys(), key=lambda key: id_freqs[key])

def solve1(input: list[str]) -> int:
    by_freq = sorted_by_freq(input)
    return by_freq[-1] * by_freq[-2] * by_freq[-3]

def solve2(input: list[str]) -> int:
    by_freq = sorted_by_freq(input)
    return by_freq[0] * by_freq[1] * by_freq[2]

input = slurp(sys.argv[1])
print(solve1(input))
print(solve2(input))

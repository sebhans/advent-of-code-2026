#!/usr/bin/python3
import sys
from pprint import pprint
from aoc_utils import slurp

def solve1(input):
    id_freqs = {}
    for id in [int(id) for id in input]:
        if id in id_freqs:
            id_freqs[id] += 1
        else:
            id_freqs[id] = 1
    by_freq = sorted(id_freqs.items(), key=lambda item: item[1])
    return by_freq[-1][0] * by_freq[-2][0] * by_freq[-3][0]

input = slurp(sys.argv[1])
print(solve1(input))

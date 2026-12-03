import sys
import math

program_name = sys.argv[0]
input_file = sys.argv[1]

with open(input_file) as f:
    data = list(f.read().splitlines())


def count_square(l1: str, l2: str, distance: int):
    assert (n := len(l1)) == len(l2)
    res = 0
    for i in range(n-distance):
        if l1[i] == l1[i+distance] == l2[i] == l2[i+distance] == "#":
            res += 1
    return res

res = 0

for i, l1 in enumerate(data):
    for j, l2 in enumerate(data):
        if i == j: continue
        if i > j: continue
        res += count_square(l1, l2, j-i)



print("part1", res)


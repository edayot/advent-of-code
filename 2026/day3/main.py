import sys
import math
from itertools import combinations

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


def iter_pairs(data: list[str], n: int, m: int):
    trees: list[tuple[int, int]] = []
    for i in range(n):
        for j in range(m):
            if data[i][j] == "#":
                trees.append((i, j))
    yield from combinations(trees, 2)



def in_bound(point: tuple[int, int], n: int, m: int):
    if point[0] < 0 or point[1] < 0: return False
    if point[0] >= n or point[1] >= m: return False
    return True

possible_squares = set()
n = len(data)
m = len(data[0])
#     A        B
for (i, j), (k, l) in iter_pairs(data, n, m):
    A = (i, j)
    B = (k, l)
    C = (i + (l-j), j - (k-i))
    D = (k + (l-j), l - (k-i))
    E = (i - (l-j), j + (k-i))
    F = (k - (l-j), l + (k-i))

    square1 = frozenset((A, B, C, D))
    square2 = frozenset((A, B, E, F))

    if all(in_bound(x, n , m) for x in square1):
        possible_squares.add(square1)
    if all(in_bound(x, n , m) for x in square2):
        possible_squares.add(square2)

# print(possible_squares)
def is_tree(point: tuple[int, int]):
    return data[point[0]][point[1]] == "#"

res = 0
for square in possible_squares:
    if all(is_tree(x) for x in square):
        res += 1
print("part2", res)
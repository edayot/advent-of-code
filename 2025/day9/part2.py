from copy import deepcopy
from typing import NamedTuple
from math import prod
from rich import print

class Tile(NamedTuple):
    x: int
    y: int

def area(t1: Tile, t2: Tile):
    return abs((t1.x - t2.x + 1)*(t1.y - t2.y + 1))

with open("sample.txt", "r") as f:
    raw = f.readlines()


tiles: list[Tile] = []
for line in raw:
    x, y = line.split(",")
    x, y = int(x), int(y)
    tiles.append(Tile(y, x))


min_x = min(tiles, key=lambda x: x.x).x
min_y = min(tiles, key=lambda x: x.y).y
max_x = max(tiles, key=lambda x: x.x).x
max_y = max(tiles, key=lambda x: x.y).y

new_tiles = []
for tile in tiles:
    new_tiles.append(Tile(tile.x - min_x, tile.y - min_y))


grid = [["."] * (max_x - min_x + 1)] * (max_y - min_y + 1)

grid = deepcopy(grid)

for tile in new_tiles:
    grid[tile.y][tile.x] = "X"

print(grid)
import sys

program_name = sys.argv[0]
input_file = sys.argv[1]

with open(input_file) as f:
    data = list(f.read().strip())

# part 1

def get_distance(data: list[str]):
    order = "roygbv"
    n = len(order)
    order_map = {x: i for i, x in enumerate(order)}
    position = 0
    for x in data:
        next_index = order_map[x]
        if position%n >= next_index:
            position = position + (n - position%n) + next_index
        else:
            position = position - position%n + next_index
    return position
print(get_distance(data))

# part 2
max_order = "rvbgyo"
new_order = []
for digit in max_order:
    new_order = new_order + [digit] * sum(1 for x in data if x == digit)
print(get_distance(new_order))
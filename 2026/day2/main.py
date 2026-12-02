import sys

program_name = sys.argv[0]
input_file = sys.argv[1]

with open(input_file) as f:
    data = f.read()

order = "roygbv"
n = len(order)
order_map = {x: i for i, x in enumerate(order)}
print(order_map)
position = 0
for x in data.strip():
    next_index = order_map[x]
    if position%n >= next_index:
        position = position + (n - position%n) + next_index
    else:
        position = position - position%n + next_index
    print(next_index, position)

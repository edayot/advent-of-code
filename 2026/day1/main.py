

import sys

program_name = sys.argv[0]
input_file = sys.argv[1]

with open(input_file) as f:
    data = f.read().splitlines()

records: dict[int, int] = {}
for x in data:
    value = int(x)
    records.setdefault(value, 0)
    records[value] += 1

res = 1

for i in range(3):
    maximum = max(records.items(), key=lambda x: x[1])[0]
    records.pop(maximum)
    res *= maximum


print(res, "part1")


res = 1

for i in range(3):
    minimum = min(records.items(), key=lambda x: x[1])[0]
    records.pop(minimum)
    res *= minimum


print(res, "part2")







from itertools import count


colors = "roygbv"

def printer(instruction: str, desired_lenght: int):
    n = len(instruction)
    for i in range(desired_lenght):
        yield instruction[i%n]

def barcode_equality(barcode: str, cand: str):
    if barcode == cand: return True
    for i, (x, y) in enumerate(zip(barcode, cand)):
        if x == "?": continue
        if x != y: return False
    return True

def get_all_subs(sub: str):
    if not "?" in sub:
        yield sub
    else:
        subs_to_process = [sub]
        subs = []
        while subs_to_process:
            s = subs_to_process.pop()
            if not "?" in s:
                subs.append(s)
            else:
                for i, x in enumerate(s):
                    if x == "?":
                        for c in colors:
                            subs_to_process.append(s[:i] + c + s[i+1:])
        yield from subs
def cheap_barcode(barcode: str):
    n = len(barcode)
    for i in range(1, n+1):
        for sub in get_all_subs(barcode[:i]):
            cand = "".join(printer(sub, n))
            if barcode_equality(barcode, cand):
                return i
    raise ValueError("UNREACHABLE")

import sys

program_name = sys.argv[0]
input_file = sys.argv[1]

with open(input_file) as f:
    data = list(f.read().strip().splitlines())

res = 0
for barcode in data:
    res += cheap_barcode(barcode)

print(res)
import re
import sys

a_pattern = r"Button A: X\+(\d+), Y\+(\d+)"
b_pattern = r"Button B: X\+(\d+), Y\+(\d+)"
prize_pattern = r"Prize: X=(\d+), Y=(\d+)"

a, b, prize = [], [], []
behaviors = [
    [a_pattern, a], [b_pattern, b], [prize_pattern, prize],
]
for line in sys.stdin:
    for behavior in behaviors:
        match = re.search(behavior[0], line)
        if match:
            coords = [int(match.group(1)), int(match.group(2))]
            behavior[1].append(coords)

for p in prize:
    p[0] += 10000000000000
    p[1] += 10000000000000
tokens = 0
for idx in range(len(a)):
    denominator = a[idx][0]*b[idx][1] - a[idx][1]*b[idx][0]
    numerator = prize[idx][0]*b[idx][1] - prize[idx][1]*b[idx][0]
    if denominator == 0:
        b_val_max = prize[idx][0]//b[idx][0]
        for offset in range(a[idx][0]):
            b_val = b_val_max - offset
            if b_val < 0:
                break
            if (prize[idx][0] - b[idx][0]*b_val)%a[idx][0] != 0:
                continue
            a_val = (prize[idx][0] - b[idx][0]*b_val)//a[idx][0]
            tokens += a_val*3 + b_val
            break
    elif numerator%denominator == 0:
        a_val = numerator//denominator
        if prize[idx][0] - a[idx][0]*a_val < 0:
            continue
        if (prize[idx][0] - a[idx][0]*a_val)%b[idx][0] != 0:
            continue
        b_val = (prize[idx][0] - a[idx][0]*a_val)//b[idx][0]
        tokens += a_val*3 + b_val
print(tokens)


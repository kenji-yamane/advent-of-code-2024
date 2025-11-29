import sys

def fit(key, lock, schematic):
  for i in range(len(key)):
    if key[i] + lock[i] > len(schematic) - 2:
      return False
  return True

schematics = [[]]
for line in sys.stdin:
  if line.strip() == "":
    schematics.append([])
  else:
    schematics[-1].append(line.strip())

keys, locks = [], []
for schematic in schematics:
  n, m = len(schematic), len(schematic[0])
  pins = []
  if schematic[0] == '#'*m:
    locks.append(pins)
  else:
    keys.append(pins)
  for col in range(m):
    pins.append(sum([1 if schematic[row][col] == '#' else 0 for row in range(n)]) - 1)

print(len(keys))
print(len(locks))
ans = 0
for key in keys:
  for lock in locks:
    if fit(key, lock, schematics[0]):
      ans += 1
print(ans)


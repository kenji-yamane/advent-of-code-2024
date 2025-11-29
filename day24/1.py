import re
import sys

def operate(a, op, b):
  if op == 'AND':
    return a&b
  elif op == 'XOR':
    return a^b
  elif op == 'OR':
    return a|b
  else:
    raise Exception('unknown operator')

def compute(wire):
  if wire in inputs:
    return inputs[wire]
  left, op, right = outputs[wire]
  left = compute(left)
  right = compute(right)
  return operate(left, op, right)

attribution = r"(...): (\d)"
operation = r"(...) (...|..) (...) -> (...)"

inputs = {}
outputs = {}
for line in sys.stdin:
  match = re.search(attribution, line)
  if match:
    inputs[match.group(1)] = int(match.group(2))
  match = re.search(operation, line)
  if match:
    outputs[match.group(4)] = [match.group(1), match.group(2), match.group(3)]

z_len = sum([1 if el[0] == 'z' else 0 for el in outputs])
z = [0]*z_len
for output in outputs:
  if output[0] == 'z':
    tens = ord(output[1]) - ord('0')
    units = ord(output[2]) - ord('0')
    z[tens*10 + units] = compute(output)
print(sum([z[idx]*2**idx for idx in range(z_len)]))


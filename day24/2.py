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

heights = {}
def compute_element(wire, z_idx):
  if wire in inputs:
    heights[wire] = 0
    return heights[wire], inputs[wire]
  left, op, right = outputs[wire]
  left_height, left = compute_element(left, z_idx)
  right_height, right = compute_element(right, z_idx)
  heights[wire] = max(left_height, right_height) + 1
  return heights[wire], operate(left, op, right)

def compute_array(query):
  z = []
  for z_idx in range(query):
    _, el = compute_element("z" + str(z_idx//10) + str(z_idx%10), z_idx)
    z.append(el)
  return z

def carry(idx, out):
  if idx == 0:
    out += list('(x00&y00)')
    return
  idx_str = str(idx//10) + str(idx%10)
  x_str, y_str = 'x' + idx_str, 'y' + idx_str
  out += list('(('+ x_str + '&' + y_str + ')|((' + x_str + '^' + y_str + ')&')
  carry(idx - 1, out)
  out += list('))')

def cell_sum(idx, out):
  if idx == 0:
    out += list('(x00^y00)')
    return
  idx_str = str(idx//10) + str(idx%10)
  x_str, y_str = 'x' + idx_str, 'y' + idx_str
  out += list('((' + x_str + '^' + y_str + ')' + '^')
  carry(idx - 1, out)
  out += list(')')

op_char = {'AND': '&', 'XOR': '^', 'OR': '|'}
def draw(wire, depth, out):
  if wire in inputs:
    out += list(wire)
    return
  left, op, right = outputs[wire]
  if heights[left] > heights[right] or (heights[left] == heights[right] and left > right):
    right, left = left, right
  out += ['(']
  draw(left, depth + 1, out)
  out += [op_char[op]]
  # out += list("[" + wire + "]")
  draw(right, depth + 1, out)
  out += [')']

def bin2dec(arr):
  return sum([arr[idx]*2**idx for idx in range(len(arr))])

attribution = r"(...): (\d)"
operation = r"(...) (...|..) (...) -> (...)"

inputs = {}
outputs = {}
for line in sys.stdin:
  match = re.search(attribution, line)
  if match:
    inputs[match.group(1)] = 0
  match = re.search(operation, line)
  if match:
    outputs[match.group(4)] = [match.group(1), match.group(2), match.group(3)]
outputs['z19'], outputs['cph'] = outputs['cph'], outputs['z19']
outputs['z13'], outputs['npf'] = outputs['npf'], outputs['z13']
outputs['nnt'], outputs['gws'] = outputs['gws'], outputs['nnt']
outputs['hgj'], outputs['z33'] = outputs['z33'], outputs['hgj']
inputs['y00'] = 1
z_len = sum([1 if el[0] == 'z' else 0 for el in outputs])
operands = [[] for _ in range(z_len)]
compute_array(z_len)
diffs = 0
for i in range(z_len):
  device, theory = [], []
  draw("z" + str(i//10) + str(i%10), 0, device)
  if i == 45:
    carry(44, theory)
  else:
    cell_sum(i, theory)
  diff = []
  for j in range(min(len(theory), len(device))):
    if device[j] != theory[j]:
      diff.append('-')
    else:
      diff.append(' ')
  device = ''.join(device)
  theory = ''.join(theory)
  if device != theory:
    print(''.join(theory))
    print(''.join(diff))
    print(device)
    print(outputs["z" + str(i//10) + str(i%10)])
    diffs += 1
print(diffs)
print(','.join(sorted(['z19', 'z13', 'nnt', 'hgj', 'cph', 'npf', 'gws', 'z33'])))


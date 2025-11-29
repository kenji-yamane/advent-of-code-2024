numeric_keypad = [
  ['7', '8', '9'],
  ['4', '5', '6'],
  ['1', '2', '3'],
  ['X', '0', 'A']
]
directional_keypad = [
  ['X', '^', 'A'],
  ['<', 'v', '>']
]
direction = {
  'row': {-1: '^', 1: 'v'},
  'column': {-1: '<', 1: '>'},
}

def invert_matrix(mat):
  ans = {}
  for i in range(len(mat)):
    for j in range(len(mat[0])):
      ans[mat[i][j]] = (i, j)
  return ans

def decode(code, times, keypad, positions):
  decoded, decoded_times = [], []
  for idx, el in enumerate(code):
    prev = 'A'
    if idx > 0:
      prev = code[idx - 1]
    diff = [positions[el][0] - positions[prev][0], positions[el][1] - positions[prev][1]]
    if diff[0] == 0 and diff[1] == 0:
      raise Exception('Repetition not implemented')
    elif diff[0] == 0:
      decoded.append(direction['column'][diff[1]//abs(diff[1])])
      decoded_times.append(abs(diff[1]))
    elif diff[1] == 0:
      decoded.append(direction['row'][diff[0]//abs(diff[0])])
      decoded_times.append(abs(diff[0]))
    elif keypad[positions[prev][0]][positions[el][1]] == 'X':
      decoded.append(direction['row'][diff[0]//abs(diff[0])])
      decoded_times.append(abs(diff[0]))
      decoded.append(direction['column'][diff[1]//abs(diff[1])])
      decoded_times.append(abs(diff[1]))
    else: # if keypad[positions[el][0]][positions[prev][1]] == 'X':
      decoded.append(direction['column'][diff[1]//abs(diff[1])])
      decoded_times.append(abs(diff[1]))
      decoded.append(direction['row'][diff[0]//abs(diff[0])])
      decoded_times.append(abs(diff[0]))
    decoded.append('A')
    decoded_times.append(times[idx])
  return decoded, decoded_times

numeric_positions = invert_matrix(numeric_keypad)
directional_positions = invert_matrix(directional_keypad)

codes = []
while True:
    try:
      codes.append(list(input().strip()))
    except EOFError:
        break

# code -> decoded1 -> decoded2 -> decoded3
ans = 0
for code in codes:
  decoded, times = decode(code, [1]*len(code), numeric_keypad, numeric_positions)
  for _ in range(2):
    decoded, times = decode(decoded, times, directional_keypad, directional_positions)
  print(sum(times), int(''.join(code[:-1])))
  ans += sum(times)*int(''.join(code[:-1]))
print(ans)


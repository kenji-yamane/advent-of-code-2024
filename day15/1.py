directions = {
  "^": (-1, 0),
  ">": (0, 1),
  "v": (1, 0),
  "<": (0, -1)
}
def push(warehouse, robot, move):
  direction = directions[move]
  target = [robot[0] + direction[0], robot[1] + direction[1]]
  while warehouse[target[0]][target[1]] == 'O':
    target[0] += direction[0]
    target[1] += direction[1]
  if warehouse[target[0]][target[1]] == '#':
    return
  while target[0] != robot[0] or target[1] != robot[1]:
    prev = [target[0] - direction[0], target[1] - direction[1]]
    warehouse[target[0]][target[1]] = warehouse[prev[0]][prev[1]]
    target = prev
  warehouse[robot[0]][robot[1]] = '.'
  robot[0] += direction[0]
  robot[1] += direction[1]

def gps_sum(warehouse):
  ans = 0
  for i in range(len(warehouse)):
    for j in range(len(warehouse[0])):
      if warehouse[i][j] == 'O':
        ans += 100*i + j
  return ans

warehouse = []
while True:
  row = input().strip()
  if row == "":
    break
  warehouse.append(list(row))

robot = None
for i in range(len(warehouse)):
  for j in range(len(warehouse[0])):
    if warehouse[i][j] == '@':
      robot = [i, j]

moves = []
while True:
    try:
      for el in input().strip():
        moves.append(el)
    except EOFError:
        break

for move in moves:
  push(warehouse, robot, move)
print(gps_sum(warehouse))


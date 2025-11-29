from collections import deque

def visit(node, warehouse):
  return node[0]*len(warehouse[0]) + node[1]

directions = {
  "^": (-1, 0),
  ">": (0, 1),
  "v": (1, 0),
  "<": (0, -1)
}
def push(warehouse, robot, move):
  direction = directions[move]
  exploration = deque([robot])
  affected = [robot]
  visited = {}
  visited[visit(robot, warehouse)] = True
  while len(exploration) > 0:
    node = exploration.popleft()
    target = [node[0] + direction[0], node[1] + direction[1]]
    if warehouse[target[0]][target[1]] == '#':
      return
    if warehouse[target[0]][target[1]] == '.':
      continue
    
    if direction[0] == 0:
      exploration.append([target[0], target[1] + direction[1]])
      affected.append([target[0], target[1]])
      affected.append([target[0], target[1] + direction[1]])
      continue
    
    neighbors = []
    if warehouse[target[0]][target[1]] == '[':
      neighbors.append([target[0], target[1]])
      neighbors.append([target[0], target[1] + 1])
    elif warehouse[target[0]][target[1]] == ']':
      neighbors.append([target[0], target[1]])
      neighbors.append([target[0], target[1] - 1])

    for neighbor in neighbors:
      if visit(neighbor, warehouse) in visited:
        continue
      visited[visit(neighbor, warehouse)] = True
      exploration.append(neighbor.copy())
      affected.append(neighbor.copy())

  while len(affected) > 0:
    node = affected.pop()
    target = [node[0] + direction[0], node[1] + direction[1]]
    warehouse[target[0]][target[1]] = warehouse[node[0]][node[1]]
    warehouse[node[0]][node[1]] = '.'
  robot[0] += direction[0]
  robot[1] += direction[1]

def gps_sum(warehouse):
  ans = 0
  for i in range(len(warehouse)):
    for j in range(len(warehouse[0])):
      if warehouse[i][j] == '[':
        ans += 100*i + j
  return ans

warehouse = []
while True:
  row = input().strip()
  if row == "":
    break
  dup = []
  for el in row:
    if el == '#' or el == '.':
      dup.append(el)
      dup.append(el)
    elif el == 'O':
      dup.append('[')
      dup.append(']')
    else:
      dup.append('@')
      dup.append('.')
  warehouse.append(dup)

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


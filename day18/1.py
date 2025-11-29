from collections import deque

def valid(space, pos):
  return 0 <= pos[0] < space and 0 <= pos[1] < space

def bfs(memory):
  distances = [[-1]*space for _ in range(space)]
  distances[0][0] = 0
  exploration = deque([[0, 0]])
  directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
  while len(exploration) > 0:
    node = exploration.popleft()
    for direction in directions:
      neighbor = [node[0] + direction[0], node[1] + direction[1]]
      if not valid(space, neighbor) or memory[neighbor[0]][neighbor[1]]:
        continue
      if distances[neighbor[0]][neighbor[1]] != -1:
        continue
      distances[neighbor[0]][neighbor[1]] = distances[node[0]][node[1]] + 1
      exploration.append(neighbor)
  return distances[-1][-1]

obstacles = []
while True:
    try:
      x, y = [int(el) for el in input().strip().split(',')]
      obstacles.append([x, y])
    except EOFError:
        break

space = 71
# space = 7

ini, fin = 1, len(obstacles)

while ini + 1 < fin:
  memory = [[False]*space for _ in range(space)]

  middle = (ini + fin)//2
  for i in range(middle):
    x, y = obstacles[i]
    memory[x][y] = True
  if bfs(memory) == -1:
    fin = middle
  else:
    ini = middle
print(','.join(str(el) for el in obstacles[ini]))


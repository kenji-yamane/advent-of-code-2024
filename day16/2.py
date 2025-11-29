from heapq import heappush, heappop
from collections import deque

def wall(maze, pos):
  return maze[pos[0]][pos[1]] == '#'

directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
def search(maze, source):
  exploration = []
  heappush(exploration, [0, [source[0], source[1], 0], None])
  cost = [[[10**8]*len(maze[0]) for _ in range(len(maze))] for _ in range(4)]
  parents = [[[[] for _ in range(len(maze[0]))] for _ in range(len(maze))] for _ in range(4)]
  cost[0][source[0]][source[1]] = 0
  destination = None
  while len(exploration) > 0:
    node = heappop(exploration)
    if node[0] == cost[node[1][2]][node[1][0]][node[1][1]] and node[2] is not None:
      parents[node[1][2]][node[1][0]][node[1][1]].append(node[2])
    if maze[node[1][0]][node[1][1]] == 'E':
      destination = [node[1][0], node[1][1]]
    for direction_idx, direction in enumerate(directions):
      neighbor = [node[1][0] + direction[0], node[1][1] + direction[1]]
      if wall(maze, neighbor):
        continue
      path_cost = node[0] + 1
      if direction_idx != node[1][2]:
        path_cost += 1000
      if path_cost > cost[direction_idx][neighbor[0]][neighbor[1]]:
        continue
      cost[direction_idx][neighbor[0]][neighbor[1]] = path_cost
      to_explore = [neighbor[0], neighbor[1], direction_idx]
      parent = (node[1][2], node[1][0], node[1][1])
      heappush(exploration, [path_cost, to_explore, parent])

  optimal = min([cost[i][destination[0]][destination[1]] for i in range(4)])
  exploration = deque()
  for i in range(4):
    if cost[i][destination[0]][destination[1]] == optimal:
      exploration.append([i, destination[0], destination[1]])
  visited = [[[False]*len(maze[0]) for _ in range(len(maze))] for _ in range(4)]
  for node in exploration:
    visited[node[0]][node[1]][node[2]] = True
  while len(exploration) > 0:
    node = exploration.popleft()
    maze[node[1]][node[2]] = 'O'
    for neighbor in parents[node[0]][node[1]][node[2]]:
      if visited[neighbor[0]][neighbor[1]][neighbor[2]]:
        continue
      visited[neighbor[0]][neighbor[1]][neighbor[2]] = True
      exploration.append(neighbor)

maze = []
while True:
    try:
      maze.append(list(input().strip()))
    except EOFError:
        break

start = None
for i in range(len(maze)):
  for j in range(len(maze[0])):
    if maze[i][j] == 'S':
      start = [i, j]
search(maze, start)
ans = 0
for row in maze:
  for el in row:
    if el == 'O':
      ans += 1
print(ans)


from heapq import heappush, heappop

def wall(maze, pos):
  return maze[pos[0]][pos[1]] == '#'

directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
def search(maze, source):
  exploration = []
  heappush(exploration, [0, [source[0], source[1], 0]])
  cost = [[[10**8]*len(maze[0]) for _ in range(len(maze))] for _ in range(4)]
  cost[0][source[0]][source[1]] = 0
  while len(exploration) > 0:
    node = heappop(exploration)
    if maze[node[1][0]][node[1][1]] == 'E':
      return node[0]
    for direction_idx, direction in enumerate(directions):
      neighbor = [node[1][0] + direction[0], node[1][1] + direction[1]]
      if wall(maze, neighbor):
        continue
      path_cost = node[0] + 1
      if direction_idx != node[1][2]:
        path_cost += 1000
      if path_cost >= cost[direction_idx][neighbor[0]][neighbor[1]]:
        continue
      cost[direction_idx][neighbor[0]][neighbor[1]] = path_cost
      heappush(exploration, [path_cost, [neighbor[0], neighbor[1], direction_idx]])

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
print(search(maze, start))


def valid(node):
  return 0 <= node[0] < len(racetrack) and 0 <= node[1] < len(racetrack[1])

directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
def neighbors(curr):
  ans = []
  for direction in directions:
    yield [curr[0] + direction[0], curr[1] + direction[1]]

def explore(racetrack, start):
  curr = start.copy()
  distance = -1
  finish = False
  while not finish:
    distance += 1
    racetrack[curr[0]][curr[1]] = distance

    finish = True
    for neighbor in neighbors(curr):
      if racetrack[neighbor[0]][neighbor[1]] == '.':
        curr = neighbor.copy()
        finish = False

def cheat(racetrack, curr):
  ans = []
  for first in neighbors(curr):
    if racetrack[first[0]][first[1]] != '#':
      continue
    for second in neighbors(first):
      if not valid(second):
        continue
      if isinstance(racetrack[second[0]][second[1]], int):
        ans.append(racetrack[second[0]][second[1]] - racetrack[curr[0]][curr[1]] - 2)
  return ans

def race(racetrack, start):
  curr = start.copy()
  ans = {}
  finish = False
  while not finish:
    hacks = cheat(racetrack, curr)
    for hack in hacks:
      if hack <= 0:
        continue
      if hack not in ans:
        ans[hack] = 0
      ans[hack] += 1
    finish = True
    for neighbor in neighbors(curr):
      if not isinstance(racetrack[neighbor[0]][neighbor[1]], int):
        continue
      if not isinstance(racetrack[curr[0]][curr[1]], int):
        continue
      if racetrack[neighbor[0]][neighbor[1]] == racetrack[curr[0]][curr[1]] + 1:
        curr = neighbor.copy()
        finish = False
  return ans

racetrack = []
while True:
    try:
      racetrack.append(list(input().strip()))
    except EOFError:
        break

start, end = None, None
for i in range(len(racetrack)):
  for j in range(len(racetrack[0])):
    if racetrack[i][j] == 'S':
      start = [i, j]
      racetrack[i][j] = '.'
    if racetrack[i][j] == 'E':
      end = [i, j]
      racetrack[i][j] = '.'
explore(racetrack, start)
possible_cheats = race(racetrack, start)
ans = 0
for cheat, occurrences in possible_cheats.items():
  if cheat >= 100:
    ans += occurrences
print(ans)


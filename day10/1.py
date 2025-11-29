from collections import deque

def valid(pos, topography):
    return 0 <= pos[0] < len(topography) and 0 <= pos[1] < len(topography[0])

topography = []
while True:
    try:
        row = input().strip()
        topography.append([int(el) if el != '.' else -2 for el in row])
    except EOFError:
        break

bfs = deque([])
scores = [[{} for _ in range(len(topography[0]))] for _ in range(len(topography))]
visited = [[False]*len(topography[0]) for _ in range(len(topography))]

for i, row in enumerate(topography):
    for j, el in enumerate(row):
        if el == 9:
            scores[i][j][i*len(topography[0]) + j] = True
            bfs.append([i, j])
            visited[i][j] = True

directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
while len(bfs) > 0:
    node = bfs.popleft()
    for direction in directions:
        neighbor = [node[0] + direction[0], node[1] + direction[1]]
        if not valid(neighbor, topography):
            continue
        if topography[neighbor[0]][neighbor[1]] == topography[node[0]][node[1]] - 1:
            for key in scores[node[0]][node[1]].keys():
                scores[neighbor[0]][neighbor[1]][key] = True
            if not visited[neighbor[0]][neighbor[1]]:
                bfs.append([neighbor[0], neighbor[1]])
                visited[neighbor[0]][neighbor[1]] = True

ans = 0
for i, row in enumerate(topography):
    for j, el in enumerate(row):
        if el == 0:
            ans += len(scores[i][j])
print(ans)


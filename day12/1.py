from collections import deque

def valid(pos, garden):
    return 0 <= pos[0] < len(garden) and 0 <= pos[1] < len(garden[0])

def bfs(node, visited, garden):
    exploration = deque([node])
    visited[node[0]][node[1]] = True
    
    directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
    perimeter, area = 0, 0
    while len(exploration) > 0:
        node = exploration.popleft()
        area += 1
        for direction in directions:
            neighbor = [node[0] + direction[0], node[1] + direction[1]]
            if not valid(neighbor, garden):
                perimeter += 1
                continue
            if garden[node[0]][node[1]] != garden[neighbor[0]][neighbor[1]]:
                perimeter += 1
                continue
            if not visited[neighbor[0]][neighbor[1]]:
                exploration.append([neighbor[0], neighbor[1]])
                visited[neighbor[0]][neighbor[1]] = True
    return area, perimeter

garden = []
while True:
    try:
        garden.append([ord(el) - ord('A') for el in input().strip()])
    except EOFError:
        break
visited = [[False]*len(garden[0]) for _ in range(len(garden))]

ans = 0
for i in range(len(garden)):
    for j in range(len(garden[0])):
        if not visited[i][j]:
            area, perimeter = bfs([i, j], visited, garden)
            ans += area*perimeter
print(ans)


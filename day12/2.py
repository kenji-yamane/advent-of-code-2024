from collections import deque

def valid(pos, garden):
    return 0 <= pos[0] < len(garden) and 0 <= pos[1] < len(garden[0])

def exploreSide(node, visitedSide, garden, directions, directionIdx):
    curr = node.copy()
    direction = directions[directionIdx]
    while valid(curr, garden):
        if garden[curr[0]][curr[1]] != garden[node[0]][node[1]]:
            break
        outside = [curr[0] + direction[0], curr[1] + direction[1]]
        if valid(outside, garden) and garden[outside[0]][outside[1]] == garden[node[0]][node[1]]:
            break
        visitedSide[directionIdx][curr[0]][curr[1]] = True
        curr[0] -= direction[1]
        curr[1] -= direction[0]

    curr = node.copy()
    while valid(curr, garden):
        if garden[curr[0]][curr[1]] != garden[node[0]][node[1]]:
            break
        outside = [curr[0] + direction[0], curr[1] + direction[1]]
        if valid(outside, garden) and garden[outside[0]][outside[1]] == garden[node[0]][node[1]]:
            break
        visitedSide[directionIdx][curr[0]][curr[1]] = True
        curr[0] += direction[1]
        curr[1] += direction[0]

def bfs(node, visitedPoint, visitedSide, garden):
    exploration = deque([node])
    visitedPoint[node[0]][node[1]] = True
    
    directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
    perimeter, area = 0, 0
    while len(exploration) > 0:
        node = exploration.popleft()
        area += 1
        for directionIdx, direction in enumerate(directions):
            neighbor = [node[0] + direction[0], node[1] + direction[1]]
            if not valid(neighbor, garden) or garden[node[0]][node[1]] != garden[neighbor[0]][neighbor[1]]:
                if not visitedSide[directionIdx][node[0]][node[1]]:
                    perimeter += 1
                    exploreSide(node, visitedSide, garden, directions, directionIdx)
                continue
            if not visitedPoint[neighbor[0]][neighbor[1]]:
                exploration.append([neighbor[0], neighbor[1]])
                visitedPoint[neighbor[0]][neighbor[1]] = True
    return area, perimeter

garden = []
while True:
    try:
        garden.append([ord(el) - ord('A') for el in input().strip()])
    except EOFError:
        break
visitedPoint = [[False]*len(garden[0]) for _ in range(len(garden))]
visitedSide = [[[False]*len(garden[0]) for _ in range(len(garden))] for _ in range(4)]

ans = 0
for i in range(len(garden)):
    for j in range(len(garden[0])):
        if not visitedPoint[i][j]:
            area, perimeter = bfs([i, j], visitedPoint, visitedSide, garden)
            ans += area*perimeter
print(ans)


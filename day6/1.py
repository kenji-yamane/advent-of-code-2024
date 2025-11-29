from sys import stdin

def invalid(lab, position):
	return position[0] < 0 or position[0] >= len(lab) or position[1] < 0 or position[1] >= len(lab[0])

def obstacle(lab, position):
	return lab[position[0]][position[1]] == '#'

delta = [[-1, 0], [0, 1], [1, 0], [0, -1]]
def move(lab, position, orientation):
	original_position = position.copy()
	position[0] += delta[orientation][0]
	position[1] += delta[orientation][1]
	if invalid(lab, position):
		return original_position, orientation
	elif obstacle(lab, position):
		return original_position, (orientation + 1)%4
	else:
		return position, orientation

lab = []
for line in stdin:
	stripped = line.strip()
	lab.append([el for el in stripped])
for i in range(len(lab)):
	for j in range(len(lab[0])):
		if lab[i][j] == '^':
			position = [i, j]
			lab[i][j] = '.'

state = [[[False]*len(lab[0]) for _ in range(len(lab))] for _ in range(4)]
trajectory = [[False]*len(lab[0]) for _ in range(len(lab))]

orientation = 0
trajectory[position[0]][position[1]] = True
state[orientation][position[0]][position[1]] = True

position, orientation = move(lab, position, orientation)
while not state[orientation][position[0]][position[1]]:
	trajectory[position[0]][position[1]] = True
	state[orientation][position[0]][position[1]] = True
	position, orientation = move(lab, position, orientation)

ans = 0
for i in range(len(trajectory)):
	for j in range(len(trajectory[0])):
		if trajectory[i][j]:
			ans += 1
			lab[i][j] = 'X'
print(ans)


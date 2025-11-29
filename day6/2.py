from sys import stdin
import time

start = time.time()

def invalid(lab, position):
	return position[0] < 0 or position[0] >= len(lab) or position[1] < 0 or position[1] >= len(lab[0])

def obstacle(lab, position):
	return lab[position[0]][position[1]] == '#'

delta = [[-1, 0], [0, 1], [1, 0], [0, -1]]
def move(lab, position, orientation):
	next_position = position.copy()
	next_position[0] += delta[orientation][0]
	next_position[1] += delta[orientation][1]
	if invalid(lab, next_position):
		return position, orientation
	elif obstacle(lab, next_position):
		return position, (orientation + 1)%4
	else:
		return next_position, orientation

def fill_steps(lab, step, source):
	backup = []
	for orientation in range(4):
		curr = source.copy()
		backup.append([orientation, curr[0], curr[1], step[orientation][curr[0]][curr[1]]])
		step[orientation][curr[0]][curr[1]] = None
		curr[0] -= delta[orientation][0]
		curr[1] -= delta[orientation][1]
		source_neighbor = curr.copy()
		while not invalid(lab, curr) and not obstacle(lab, curr):
			backup.append([orientation, curr[0], curr[1], step[orientation][curr[0]][curr[1]]])
			step[orientation][curr[0]][curr[1]] = source_neighbor.copy()
			curr[0] -= delta[orientation][0]
			curr[1] -= delta[orientation][1]
	return backup

def unfill_steps(step, backup):
	for record in backup:
		step[record[0]][record[1]][record[2]] = record[3]

def cycle(state, step, position, orientation):
	backup = []
	position = step[orientation][position[0]][position[1]].copy()
	orientation = (orientation + 1)%4
	while not state[orientation][position[0]][position[1]]:
		backup.append([orientation, position[0], position[1], state[orientation][position[0]][position[1]]])
		state[orientation][position[0]][position[1]] = True
		if step[orientation][position[0]][position[1]] is None:
			recover_state(state, backup)
			return False
		position = step[orientation][position[0]][position[1]].copy()
		orientation = (orientation + 1)%4
	recover_state(state, backup)
	return True

def recover_state(state, backup):
	for record in backup:
		state[record[0]][record[1]][record[2]] = record[3]

lab = []
for line in stdin:
	stripped = line.strip()
	lab.append([el for el in stripped])

step = [[[None]*len(lab[0]) for _ in range(len(lab))] for _ in range(4)]
for i in range(len(lab)):
	for j in range(len(lab[0])):
		if lab[i][j] == '#':
			fill_steps(lab, step, [i, j])
		if lab[i][j] == '^':
			position = [i, j]
			lab[i][j] = '.'

state = [[[False]*len(lab[0]) for _ in range(len(lab))] for _ in range(4)]
trajectory = [[False]*len(lab[0]) for _ in range(len(lab))]

orientation = 0
trajectory[position[0]][position[1]] = True
state[orientation][position[0]][position[1]] = True

ans = 0
next_position, next_orientation = move(lab, position, orientation)
while not state[next_orientation][next_position[0]][next_position[1]]:
	if position != next_position and not trajectory[next_position[0]][next_position[1]]:
		backup = fill_steps(lab, step, next_position)
		if cycle(state, step, position, orientation):
			ans += 1
		unfill_steps(step, backup)

	position, orientation = next_position, next_orientation
	trajectory[position[0]][position[1]] = True
	state[orientation][position[0]][position[1]] = True
	next_position, next_orientation = move(lab, position, orientation)

end = time.time()
print(end - start)
print(ans)


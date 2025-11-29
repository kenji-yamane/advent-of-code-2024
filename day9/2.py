from heapq import heappush, heappop

inf = 10**8

def unpack(packed):
	files = []
	spaces = [[] for _ in range(10)]
	for idx in range(len(packed)):
		if idx%2 == 0:
			files.append([[packed[idx], idx]]) # idx//2 repeated packed[idx] times
		else:
			files.append([])
			heappush(spaces[packed[idx]], idx)
	return files, spaces

def compact_reorder(files, spaces):
	for idx in range(len(packed) - 1, -1, -1):
		if idx%2 != 0:
			continue
		leftmost_valid_space, leftmost_idx = [inf], None
		for space_idx in range(files[idx][0][0], 10):
			space = spaces[space_idx]
			if len(space) > 0 and space[0] < files[idx][0][1] and space[0] < leftmost_valid_space[0]:
				leftmost_valid_space = space
				leftmost_idx = space_idx
		if leftmost_valid_space[0] == inf:
			continue
		heappush(spaces[leftmost_idx - files[idx][0][0]], leftmost_valid_space[0])
		files[leftmost_valid_space[0]].append(files[idx][0])
		heappop(leftmost_valid_space)
		files[idx].pop()

def checksum(files, packed):
	disk = []
	for idx in range(len(files)):
		occupied = 0
		for f in files[idx]:
			occupied += f[0]
			for _ in range(f[0]):
				disk.append(f[1]//2)
		for _ in range(packed[idx] - occupied):
			disk.append(None)
	ans = 0
	for idx, val in enumerate(disk):
		if val == None:
			continue
		ans += idx*val
	return ans

packed_str = input().strip()
packed = [int(el) for el in packed_str]
files, spaces = unpack(packed)
compact_reorder(files, spaces)
print(checksum(files, packed))


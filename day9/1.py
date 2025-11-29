def unpack(packed):
	ans = []
	for idx in range(len(packed)):
		for _ in range(packed[idx]):
			if idx%2 == 0:
				ans.append(idx//2)
			else:
				ans.append(None)
	return ans

def compact_reorder(disk):
	ini, fin = 0, len(disk) - 1
	while ini < fin:
		if disk[ini] != None:
			ini += 1
		elif disk[fin] == None:
			fin -= 1
		else:
			disk[ini] = disk[fin]
			fin -= 1
	return fin

def checksum(disk):
	ans = 0
	for idx, val in enumerate(disk):
		if val == None:
			continue
		ans += idx*val
	return ans

disk_str = input().strip()
disk = [int(el) for el in disk_str]
disk = unpack(disk)
fin = compact_reorder(disk)
print(checksum(disk[0:fin + 1]))


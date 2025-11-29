import re
import sys

wide = 101
tall = 103

positions = []
velocities = []
for line in sys.stdin:
  posx, posy, velx, vely = map(int, re.findall(r"[-]?\d+", line))
  positions.append([posx, posy])
  velocities.append([velx, vely])

quadrants = [0]*4
elapsed = 100
for robot in range(len(positions)):
  positions[robot][0] += velocities[robot][0]*elapsed + wide*abs(velocities[robot][0])*elapsed
  positions[robot][0] %= wide
  positions[robot][1] += velocities[robot][1]*elapsed + tall*abs(velocities[robot][1])*elapsed
  positions[robot][1] %= tall
  
  if wide%2 != 0 and positions[robot][0] == wide//2:
    continue
  if tall%2 != 0 and positions[robot][1] == tall//2:
    continue
  if positions[robot][0] < wide//2 and positions[robot][1] < tall//2:
    quadrants[0] += 1
  elif positions[robot][0] < wide//2:
    quadrants[1] += 1
  elif positions[robot][1] < tall//2:
    quadrants[2] += 1
  else:
    quadrants[3] += 1
ans = 1
for el in quadrants:
  ans *= el
print(ans)


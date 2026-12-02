import sys

MOD = 6

def dist(a,b,m):
  a = a%m
  b = b%m
  if a == b:
    return m

  return (m + (b-a))%m

s = sys.stdin.readline().rstrip()
positions = [0]

for c in s:
  match c:
    case 'r':
        positions.append(0)
    case 'o':
        positions.append(1)
    case 'y':
        positions.append(2)
    case 'g':
        positions.append(3)
    case 'b':
        positions.append(4)
    case 'v':
        positions.append(5)
    case _:
        pass

distance = 0
for i in range(len(positions)-1):
    distance += dist(positions[i], positions[i+1], MOD)

print(distance)


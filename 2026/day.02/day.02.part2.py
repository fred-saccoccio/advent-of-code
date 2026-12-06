import sys

MOD = 6

def dist(a,b,m):
    a = a%m
    b = b%m
    if a == b:
        return m
    return (m + (b-a))%m

def update(d,k):
    if k in d.keys():
        d[k] += 1
    else:
        d[k] = 1

def has_positions(occ):
    return sum([_o[1] for _o in occ.items()]) > 0

s = sys.stdin.readline().rstrip()
occurences = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0}

positions = [0]

for c in s:
    index = -1
    match c:
        case 'r':
            index = 0
            positions.append(0)
        case 'o':
            index = 1 
            positions.append(1)
        case 'y':
            index = 2
            positions.append(2)
        case 'g':
            index = 3
            positions.append(3)
        case 'b':
            index = 4
            positions.append(4)
        case 'v':
            index = 5
            positions.append(5)
        case _:
            pass

    if index != -1:
        update(occurences, index)

current_pos = 0
next_pos = 0
distance = 0
while has_positions(occurences):
    # Compute next
    for i in range(6):
        if occurences[(current_pos - i)%MOD] > 0:
            next_pos = (current_pos - i)%MOD
            break
    # Evaluate the distance
    distance += dist(current_pos, next_pos, MOD) + MOD*(occurences[next_pos]-1)

    # Consume the position
    occurences[next_pos] = 0
    current_pos = next_pos

print(distance)


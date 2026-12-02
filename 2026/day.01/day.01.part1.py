import sys

freqs = {}

for line in sys.stdin:
    line = line.rstrip()
    
    if len(line) == 0:
        continue
    
    n = int(line)
    
    if n in freqs.keys():
        freqs[n] += 1
    else:
        freqs[n] = 1
t = []
for k,v in freqs.items():
    t.append((k,v))

t.sort(key=lambda x: x[1], reverse=True)

flag = t[0][0] * t[1][0] * t[2][0] 
print(flag)


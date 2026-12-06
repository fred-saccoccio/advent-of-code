import sys

grid = []

for line in sys.stdin:
    grid.append(line.rstrip())

HEIGHT = len(grid)
WIDTH = len(grid[0])

squares = 0

for l in range(len(grid)):
    for c in range(len(grid[l])):
        if grid[l][c] == '#':
#            print(f"tree match at ({l},{c})")
            for j in range(c+1,WIDTH):
                if grid[l][j] == '#':
                    w = j-c
                    if l+w < HEIGHT and grid[l+w][c] == '#' and grid[l+w][j] == '#':
                        squares += 1

print(squares)

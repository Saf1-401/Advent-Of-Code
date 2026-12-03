with open("input.txt") as f:
    grid = [line for line in f.read().splitlines()]

squares = 0
for i in range(len(grid)-1):
    for j in range(len(grid[i])-1):
        if grid[i][j] == '#':
            k = 1
            while k <= len(grid[i])-i-1:
                rot_i = 0
                rot_j = k-rot_i
                while rot_i != k and j-rot_i >= 0:
                    rot_j = k-rot_i
                    if j+rot_j < len(grid[i]) and grid[i+rot_i][j+rot_j] == '#' and grid[i+rot_j][j-rot_i] == '#' and grid[i+rot_i+rot_j][j+rot_j-rot_i] == '#':
                        squares += 1
                    rot_i += 1
                k += 1
print(squares)
with open("input.txt") as f:
    grid = [line for line in f.read().splitlines()]

squares = 0
for i in range(len(grid)-1):
    for j in range(len(grid[i])-1):
        if grid[i][j] == '#':
            k = 1
            while i+k <= len(grid)-1 and j+k <= len(grid[i])-1:
                if grid[i+k][j+k] == '#' and grid[i+k][j] == '#' and grid[i][j+k] == '#':
                    squares += 1
                k += 1
print(squares)
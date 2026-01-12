with open("input.txt") as f:
    arr = f.read().splitlines()

def valid(i,j):
    if (i < 0 or i >= len(arr)) or (j < 0 or j >= len(arr[i])):
        return False
    return True

dirs = [
        (-1, -1), (-1, 0), (-1, 1),
        ( 0, -1),          ( 0, 1),
        ( 1, -1), ( 1, 0), ( 1, 1)
        ]

def check(i,j):
    adj = 0
    for (dir_i, dir_j) in dirs:
        if valid(i+dir_i, j+dir_j) and arr[i+dir_i][j+dir_j] == '@':
            adj += 1
        if adj == 4:
            return False
    
    return True


total = 0
for i in range(len(arr)):
    for j in range(len(arr[i])):
        if arr[i][j] == '@':
            if check(i,j): total += 1

print(total)
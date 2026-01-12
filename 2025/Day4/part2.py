with open("input.txt") as f:
    arr = f.read().splitlines()

for i, row in enumerate(arr):
    arr[i] = list(row)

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
        if valid(i+dir_i, j+dir_j) and (arr[i+dir_i][j+dir_j] == '@' or arr[i][j] == 'x'):
            adj += 1
        if adj == 4:
            return False
    
    return True


total = 0
rem_arr = []
rem_check = True
while rem_check:
    rem_check = False
    for i in range(len(arr)):
        for j in range(len(arr[i])):
            if arr[i][j] == '@':
                if check(i,j): 
                    arr[i][j] = 'x'
                    rem_check = True
                    total += 1

    for i in range(len(arr)):
        for j in range(len(arr[i])):
            if arr[i][j] == 'x':
                arr[i][j] == '.'

print(total)
from collections import deque

with open("input.txt") as f:
    arr = f.read().splitlines()

start = (0,arr[0].find('S'))
q = deque([start])
visited = set([])
total = 0
while q:
    i,j = q.popleft()
    if (i, j) not in visited and i+1 < len(arr):
        visited.add((i, j))
        if arr[i+1][j] == '^':
            if (i+1, j-1) not in visited:
                q.append((i+1, j-1))
            if (i+1, j-+1) not in visited:
                q.append((i+1, j+1))
            total += 1
        else:
            if (i+1, j) not in visited:
                q.append((i+1, j))

print(total)
from collections import deque

with open("input.txt") as f:
    arr = f.read().splitlines()

for i, row in enumerate(arr):
    arr[i] = row.split(' ')
    arr[i] = arr[i][:-1]

for i, row in enumerate(arr):
    for j, item in enumerate(row):
        if j > 0: arr[i][j] = tuple(map(int, item[1:-1].split(','))) 
        else: arr[i][j] = item[1:-1]


def bfs(start, goal):
    visited = set()
    q = deque()

    q.append(([0] * len(goal), 0))

    while q:
        config, press = q.popleft()

        if config == goal:
            return press

        for buttons in start:

            new_config = config[:]
            for button in buttons:
                new_config[button] = 1 - new_config[button]

            if tuple(new_config) in visited:
                continue

            visited.add(tuple(new_config))
            q.append((new_config, press + 1))

total = 0
for mach in arr:
    start = mach[1:]
    config = mach[0]
    goal = []
    for item in config:
        if item == '.': goal.append(0)
        else: goal.append(1)
    total += bfs(start,goal)

print(total)


    




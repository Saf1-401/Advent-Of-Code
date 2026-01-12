from collections import deque

with open("sample.txt") as f:
    arr = f.read().splitlines()

for i, row in enumerate(arr):
    arr[i] = row.split(' ')
    arr[i] = arr[i][1:]


for i, row in enumerate(arr):
    for j, item in enumerate(row):
        arr[i][j] = tuple(map(int, item[1:-1].split(','))) 

def bfs(start, goal):
    visited = {}
    q = deque()

    q.append(([0] * len(goal), 0))

    while q:
        config, press = q.popleft()

        if config == goal:
            return press
        
        diff_arr = []
        for i in range(len(config)):
            diff = goal[i] - config[i]
            diff_arr.append(diff)
        
        if tuple(diff_arr) in visited:
            return press + visited[tuple(diff_arr)]

        for buttons in start:

            new_config = config[:]
            for button in buttons:
                new_config[button] += 1

            new_press = press + 1
            if visited.get(tuple(new_config), float("inf")) < new_press:
                continue

            visited[tuple(new_config)] = new_press
            
            q.append((new_config, new_press))
total = 0
for mach in arr:
    start = mach[:-1]
    goal = mach[-1]
    total += bfs(start,goal)

print(total)

# def score(config, goal):
#     val = 0
#     for i in range(len(config)):
#         diff = goal[i] - config[i]
#         if diff < 0 : return False
#         val += diff
        
#     return val

# def bfs(start, goal):
#     visited = set()
#     q = PriorityQueue()

#     q.put((score([0] * len(goal), goal), [0] * len(goal), 0))
#     visited.add(tuple([0] * len(goal)))

#     while q:
#         val, config, press = q.get()

#         if tuple(config) == goal:
#             return press
        
#         if not score(config, goal):
#             continue

#         for buttons in start:

#             new_config = config[:]
#             for button in buttons:
#                 new_config[button] += 1

#             if tuple(new_config) in visited:
#                 continue
#             visited.add(tuple(new_config))

#             new_val = score(new_config, goal)
            
#             q.put((new_val, new_config, press + 1))


    




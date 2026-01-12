from collections import deque

with open("input.txt") as f:
    arr = f.read().splitlines()

outs = {}
for item in arr:
    item = item.split(" ")
    outs.setdefault(item[0][0:3], []).extend(item[1:])

def bfs(start, goal):
    q = deque()
    q.append(start)
    paths = 0

    while q:
        cable = q.popleft()

        if cable == goal:
            paths += 1
            continue

        for out in outs[cable]:
            q.append(out)

    return paths

print(bfs('you','out'))
    




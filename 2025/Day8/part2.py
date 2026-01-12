from collections import deque
with open("input.txt") as f:
    arr = f.read().splitlines()

for i,item in enumerate(arr):
    arr[i] = tuple([int(x) for x in item.split(',')])

dists = []

for i,item1 in enumerate(arr):
    dist_arr = []
    for j,item2 in enumerate(arr[i+1:]):
        x1, y1, z1 = item1
        x2, y2, z2 = item2

        dist = (((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)**(1/2))
        dists.append((dist, i, j+i+1))

dists.sort()
links = {}

def full():
    q = deque([list(links.keys())[0]])
    visited = set()
    total = 0
    while q:
        item = q.popleft()
        if item not in visited:
            visited.add(item)
            total += 1
            for link in links[item]:
                q.append(link)
    
    return total == len(arr)


for _, i, j in dists:
    links.setdefault(i, []).append(j)
    links.setdefault(j, []).append(i)
    if full():
        print(arr[i][0]*arr[j][0])
        break
    


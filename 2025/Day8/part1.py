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

        dist = round(((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)**(1/2))
        dists.append((dist, i, j+i+1))

dists.sort()

links = {}

for _, i, j in dists[0:1000]:
    links.setdefault(i, []).append(j)
    links.setdefault(j, []).append(i)

circuits = []
visited = set()
q = deque()
for key in links:
    q.append(key)
    circuit = []
    while q:
        item = q.popleft()
        if item not in visited:
            visited.add(item)
            circuit.append(item)
            for link in links[item]:
                q.append(link)
                
    if circuit: circuits.append(circuit)

circuits.sort(key=len, reverse=True)
print(len(circuits[0])*len(circuits[1])*len(circuits[2]))
import heapq

with open("input.txt") as f:
    arr = [int(line) for line in f.read().splitlines()]

count = {}
for num in arr:
    count[num] = count.get(num,0)-1

ranks = []
for key in count.keys():
    heapq.heappush(ranks,(count[key],key))

print(heapq.heappop(ranks)[1]*heapq.heappop(ranks)[1]*heapq.heappop(ranks)[1])
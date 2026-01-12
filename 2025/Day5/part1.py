with open("input.txt") as f:
    arr = f.read().split("\n\n")

for i, item in enumerate(arr):
    arr[i] = item.split("\n")
ranges, ids = arr[0], list(map(int,arr[1]))
for i, item in enumerate(ranges):
    ranges[i] = tuple(item.split("-"))
ranges = [(int(start), int(end)) for (start,end) in ranges]

total = 0
for id in ids:
    for (start, end) in ranges:
        if start <= id <= end:
            total += 1
            break


print(total)


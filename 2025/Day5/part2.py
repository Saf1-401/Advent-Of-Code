with open("input.txt") as f:
    arr = f.read().split("\n\n")

for i, item in enumerate(arr):
    arr[i] = item.split("\n")
ranges = arr[0]
for i, item in enumerate(ranges):
    ranges[i] = tuple(item.split("-"))
ranges = [(int(start), int(end)) for (start,end) in ranges]

ranges.sort(reverse = True)
final_ranges = []

curr = ranges.pop()
while ranges:
    start, end = curr
    start1, end1 = ranges.pop()

    if start1 <= end <= end1:
        curr = start, end1
    elif end < start1:
        final_ranges.append(curr)
        curr = (start1,end1)

final_ranges.append(curr)      

total = 0
for start, end in final_ranges:
    total += end - start + 1

print(total)
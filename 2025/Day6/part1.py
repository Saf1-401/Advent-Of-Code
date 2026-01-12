from math import prod

with open("input.txt") as f:
    arr = f.read().splitlines()

for j,line in enumerate(arr):
    arr[j] = line.split(" ")
    arr[j] = [item for item in arr[j] if item.strip() != ""]

def eq(nums, op):
    if op == '+':
        return sum(nums)  
    elif op == "*":
        return prod(nums)

total = 0
for j in range(len(arr[0])):
    nums = []
    op = arr[-1][j]
    for i in range(len(arr)-1):
        nums.append(int(arr[i][j]))
    
    total += eq(nums, op)

print(total)
from math import prod

with open("input.txt") as f:
    arr = f.read().splitlines()

arr[-1] = arr[-1].split(" ")

new_signs = []
sign = None
dig = 1
for item in arr[-1]:
    if item != '':
        if sign != None:
            new_signs.append((sign,dig))
        sign = item
        dig = 1
    else: dig += 1

new_signs.append((sign, dig))

arr.pop()

def eq(nums, op):
    if op == '+':
        return sum(nums)  
    elif op == "*":
        return prod(nums)

total = 0
j = 0
dig = 0
ind = 0
curr = new_signs[ind]
nums = []
while j < len(arr[0]):
    num = ""
    for i in range(len(arr)):
        num += arr[i][j]
    dig += 1
    j += 1
    nums.append(int(num))
    if dig == curr[1]:
        total += eq(nums, curr[0])
        j+=1
        dig = 0
        nums = []
        if ind < len(new_signs)-1:
            ind += 1
            curr = new_signs[ind]
print(total)
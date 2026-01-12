f = open("input.txt")
arr = f.read().splitlines()
for i, el in enumerate(arr):
    if el[0] == 'L':
        arr[i] = -int(el[1:])
    else:
        arr[i] = int(el[1:])

curr = 50
zeros = 0

for num in arr:
    new = (curr + num) % 100
    zeros += abs(num) // 100
    if new == 0 or (curr != 0 and (new > curr and num < 0) or (new < curr and num > 0)):
        zeros += 1
    curr = new
    

print(zeros)
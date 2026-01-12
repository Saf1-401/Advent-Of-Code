f = open("sample.txt")
arr = f.read().splitlines()
for i, el in enumerate(arr):
    if el[0] == 'L':
        arr[i] = -int(el[1:])
    else:
        arr[i] = int(el[1:])

curr = 50
zeros = 0

for num in arr:
    curr = (curr + num) % 100
    if curr == 0:
        zeros += 1

print(zeros)



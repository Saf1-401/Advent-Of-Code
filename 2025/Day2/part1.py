with open("input.txt") as f:
    arr = f.read().split(',')

total = 0
for num_range in arr:
    a, b = num_range.split('-')
    for i in range(int(a), int(b)+1):
        num = str(i)
        if num[0:len(num)//2] == num [len(num)//2:]:
            total += i

print(total)



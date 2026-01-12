with open("input.txt") as f:
    arr = f.read().split(',')

total = 0
for num_range in arr:
    a, b = num_range.split('-')
    for i in range(int(a), int(b)+1):
        num = str(i)
        for j in range(len(num)//2,0,-1):
            if len(num) % j == 0:
                start = 0
                end = j
                curr = num[start:end]
                invalid = True
                while end < len(num):
                    start, end = start + j, end + j
                    new = num[start:end]
                    if curr != new:
                        invalid = False
                        break
                if invalid:
                    total += int(num)
                    break

print(total)
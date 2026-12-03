with open("input.txt") as f:
    arr = [int(line) for line in f.read().splitlines()]

count = {}
for num in arr:
    count[num] = count.get(num,0)-1

ranks = []
for key in count.keys():
    ranks.append((count[key],key))
    i = len(ranks)-1
    while i>=1:
        if ranks[i][0]>ranks[i-1][0]:
            ranks[i], ranks[i-1] = ranks[i-1], ranks[i]
        i -= 1
    if len(ranks) == 4: ranks.pop()


print(ranks[0][1]*ranks[1][1]*ranks[2][1])
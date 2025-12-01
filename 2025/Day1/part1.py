input = open("input.txt", "r")

left = []
right = []

for line in input:
    left_num = int(line.split()[0])
    right_num = int(line.split()[1])
    left.append(left_num)
    right.append(right_num)

input.close()

left.sort()
right.sort()

total = 0
for i in range(len(left)):
    total += abs(left[i]-right[i])


print(total)
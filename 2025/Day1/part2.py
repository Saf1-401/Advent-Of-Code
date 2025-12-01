input = open("input.txt", "r")

left = []
right = []

for line in input:
    left_num = int(line.split()[0])
    right_num = int(line.split()[1])
    left.append(left_num)
    right.append(right_num)

input.close()

total = 0
for i in range(len(left)):
    counter = 0
    for j in range(len(right)):
        if right[j] == left[i]:
            counter += 1
    total += counter * left[i]

print(total)
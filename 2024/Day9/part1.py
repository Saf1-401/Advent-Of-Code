input = open("Day9\input.txt", "r")
text = input.read().strip()

blocks = []

for i in range(len(text)):
    if i % 2 == 0:
        for j in range(int(text[i])):
            blocks.append(i//2)
    else:
        for j in range(int(text[i])):
            blocks.append("x")

i = 0
j = len(blocks) - 1

while i != j:
    while blocks[i] != 'x' and i != j:
        i += 1
    while blocks[j] == 'x' and i != j:
        j -= 1

    blocks[i], blocks[j] = blocks[j], blocks[i]

total = 0
i = 0
while blocks[i] != "x":
    total += blocks[i] * i
    i += 1

print(total)

        




input.close()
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

while j >= 0:
    while blocks[j] == 'x' and i != j:
        j -= 1
    
    l = j
    current = blocks[l]
    quantity = 0
    while blocks[l] == current:
        quantity += 1
        l -= 1
    
    i = 0
    found_space = False
    while i != j and not found_space:
        i += 1

        k = i
        space = 0
        while blocks[k] == 'x':
            space += 1
            k += 1
        
        if space >= quantity:
            found_space = True
        else:
            i = k

    
    
    if space >= quantity:
        while quantity > 0:
            blocks[i], blocks[j] = blocks[j], blocks[i]
            i += 1
            j -= 1
            quantity -= 1
    else:
        j = l

total = 0
i = 0
for i in range(len(blocks)):
    if blocks[i] != 'x':
        total += blocks[i] * i
    i += 1

print(total)

        




input.close()
input = open("input.txt", "r")
text = input.read()
array = text.split("\n")

total = 0
for i in range(1, len(array)-1):
    for j in range(1, len(array[i])-1):
        if (array[i-1][j-1] + array[i][j] + array[i+1][j+1] in ("MAS", "SAM")) and (array[i-1][j+1] + array[i][j] + array[i+1][j-1] in ("MAS", "SAM")):
            total += 1

print(total)
input.close()
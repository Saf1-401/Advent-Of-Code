input = open("input.txt", "r")
text = input.read()
array = text.split("\n")

total = 0
print(text)
for i in range(len(array)):
    for j in range(len(array[i])):
        if len(array[i]) - 4 >= j:
            if array[i][j:j+4] == "XMAS":
                total += 1

        if j >= 3:
            if array[i][j-3:j+1] == "SAMX":
                total += 1

        if len(array) - 4 >= i: 
            if array[i][j]+array[i+1][j]+array[i+2][j]+array[i+3][j] == "XMAS":
                total += 1

        if i >= 3:
            if array[i][j]+array[i-1][j]+array[i-2][j]+array[i-3][j] == "XMAS":
                total += 1

        if len(array[i]) - 4 >= j and len(array) - 4 >= i:
            if array[i][j]+array[i+1][j+1]+array[i+2][j+2]+array[i+3][j+3] == "XMAS":
                total += 1

        if j >= 3 and i >= 3:
            if array[i][j]+array[i-1][j-1]+array[i-2][j-2]+array[i-3][j-3] == "XMAS":
                total += 1

        if j >= 3 and len(array) - 4 >= i:
            if array[i][j]+array[i+1][j-1]+array[i+2][j-2]+array[i+3][j-3] == "XMAS":
                total += 1

        if i >= 3 and len(array[i]) - 4 >= j:
            if array[i][j]+array[i-1][j+1]+array[i-2][j+2]+array[i-3][j+3] == "XMAS":
                total += 1
                
print(total)
input.close()
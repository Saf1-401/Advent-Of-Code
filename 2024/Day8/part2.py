input = open("Day8\input.txt", "r")
text = input.read()
array = text.split("\n")

arr = []
for i in range(len(array)):
    for j in range(len(array[i])):
        if array[i][j] != ".":
            arr.append((array[i][j], i, j))

arr.sort()

total_set = []

current = (None,None,None)
i = 0
while len(arr) > 0:
    if i == len(arr) or current[0] != arr[i][0]:
        if i != 0:
            arr.pop(0)
            if len(arr) != 0:
                total_set.append((arr[0][1], arr[0][2]))
                i = 1
                current = arr[0]
        else:
            current = arr[0]
            total_set.append((arr[0][1], arr[0][2]))
            i += 1
        
    else:
        total_set.append((arr[i][1], arr[i][2]))

        i_diff = arr[i][1] - current[1]
        j_diff = arr[i][2] - current[2]

        
        i1 = current[1] - i_diff
        j1 = current[2] - j_diff
        while i1 > -1 and i1 < len(array) and j1 > -1 and j1 < len(array[i1]):
            node = (i1, j1)
            total_set.append(node)
            i1 -= i_diff
            j1 -= j_diff

        i1 = arr[i][1]  + i_diff
        j1 = arr[i][2]  + j_diff
        while i1 > -1 and i1 < len(array) and j1 > -1 and j1 < len(array[i1]):
            node = (i1, j1)
            total_set.append(node)
            i1 += i_diff
            j1 += j_diff

        i += 1


print(len(set(total_set)))

input.close()
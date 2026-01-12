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
                i = 1
                current = arr[0]
        else:
            current = arr[0]
            i += 1
        
    else:
        i_diff = arr[i][1] - current[1]
        j_diff = arr[i][2] - current[2]

        node1 = (current[1] - i_diff, current[2] - j_diff)
        node2 = (arr[i][1]  + i_diff, arr[i][2]  + j_diff)

        if node1[0] > -1 and node1[0] < len(array) and node1[1] > -1 and node1[1] < len(array[i]):
            total_set.append(node1)
        
        if node2[0] > -1 and node2[0] < len(array) and node2[1] > -1 and node2[1] < len(array[i]):
            total_set.append(node2)
        i += 1


    
print(len(set(total_set)))

input.close()
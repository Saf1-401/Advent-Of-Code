input = open("Day6\sample.txt", "r")
text = input.read()
array = text.split("\n")

counter = 0
start = None
found = False 

arr = []
for i in range(len(array)):
    sub = []
    for j in range(len(array[i])):
        if array[i][j] == ".":
            sub.append(".")
        elif array[i][j] == "#":
            sub.append("#")
        elif array[i][j] == "^":
            sub.append(".")
            start = (i,j)
    arr.append(sub)

input.close()

def simulate(arr, start):
    i = start[0]
    j = start[1]
    direction = "^"
    travelled = 0

    while i != -1 and i != len(arr) and j != -1 and j != len(arr[i]):

        while direction == "^" and i != -1:
            if arr[i][j] == "#":
                i+=1
                direction = ">"
                break
            if arr[i][j] == ".":
                arr[i][j] = "^"
                travelled += 1
            i -= 1
            
        while direction == ">" and j != len(arr[i]):
            if arr[i][j] == "#":
                j-=1
                direction = "v"
                break
            if arr[i][j] == ".":
                arr[i][j] = ">"
                travelled += 1
            j += 1

        while direction == "v" and i != len(arr):
            if arr[i][j] == "#":
                i-=1
                direction = "<"
                break
            if arr[i][j] == ".":
                arr[i][j] = "v"
                travelled += 1
            i+=1
                
        while direction == "<" and j != -1:
            if arr[i][j] == "#":
                j+=1
                direction = "^"
                break
            if arr[i][j] == ".":
                arr[i][j] = "<"
                travelled += 1
            j -= 1
    return travelled

print(simulate(arr, start))

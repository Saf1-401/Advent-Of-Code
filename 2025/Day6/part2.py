import copy
input = open("Day6\input.txt", "r")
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

def check_condition(arr, i, j, direction):
    if direction == "^" and i != -1:
        return arr[i][j] == "^"
    elif direction == ">" and j != len(arr[i]):
        return arr[i][j] == ">"
    elif direction == "v" and i != len(arr):
        return arr[i][j] == "v"
    elif direction == "<" and j != -1:
        return arr[i][j] == "<"

def simulate(arr, start, initial_direction, checking):
    i = start[0]
    j = start[1]
    direction = initial_direction
    travelled = 0
    loops = []

    
    while i != -1 and i != len(arr) and j != -1 and j != len(arr[i]) and not check_condition(arr, i, j, direction):
        while direction == "^" and i != -1 and not check_condition(arr, i, j, direction):
            if arr[i][j] == "#" or arr[i][j] == "O":
                i+=1
                direction = ">"
                break
            elif arr[i][j] == "." and checking:
                arr[i][j] = "^"
                travelled += 1
            if i-1 != -1 and arr[i-1][j] != "#" and not checking:
                arr0 = copy.deepcopy(arr)
                arr0[i-1][j] = "O"
                i0 = i-1
                j0 = j
                if not simulate(arr0, start, "^", True):
                    loops.append((i0,j0))
                
            i -= 1
            
        while direction == ">" and j != len(arr[i]) and not check_condition(arr, i, j, direction):
            if arr[i][j] == "#" or arr[i][j] == "O":
                j-=1
                direction = "v"
                break
            elif arr[i][j] == "." and checking:
                arr[i][j] = ">"
                travelled += 1
            if j + 1 != len(arr[i]) and arr[i][j+1] != "#" and not checking:
                arr0 = copy.deepcopy(arr)
                arr0[i][j+1] = "O"
                i0 = i
                j0 = j+1
                # use start instead
                if not simulate(arr0, start, "^", True):
                    loops.append((i0,j0))
            j += 1


        while direction == "v" and i != len(arr) and not check_condition(arr, i, j, direction):
            if arr[i][j] == "#" or arr[i][j] == "O":
                i-=1
                direction = "<"
                break
            elif arr[i][j] == "." and checking:
                arr[i][j] = "v"
                travelled += 1
            if i + 1 != len(arr) and arr[i+1][j] != "#" and not checking:
                arr0 = copy.deepcopy(arr)
                arr0[i+1][j] = "O"
                i0 = i+1
                j0 = j
                if not simulate(arr0, start, "^", True):
                    loops.append((i0,j0))

            i+=1
                
        while direction == "<" and j != -1 and not check_condition(arr, i, j, direction):
            if arr[i][j] == "#" or arr[i][j] == "O":
                j+=1
                direction = "^"
                break
            elif arr[i][j] == "." and checking:
                arr[i][j] = "<"
                travelled += 1
            if j-1 != -1 and arr[i][j-1] != "#" and not checking:
                arr0 = copy.deepcopy(arr)
                arr0[i][j-1] = "O"
                i0 = i
                j0 = j-1
                if not simulate(arr0, start, "^", True):
                    loops.append((i0,j0))

            j -= 1

        if check_condition(arr, i, j, direction):
            return 0
    
    loops = list(dict.fromkeys(loops))
    return (loops, travelled)

print(len(simulate(arr, start, "^", False)[0]))



input.close()
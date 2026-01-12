input = open("input.txt", "r")

def descending(array):
    for i in range(len(array)-1):
        if array[i] <= array[i+1] or array[i] - array[i+1] > 3:
            return False
    return True

def ascending(array):
    for i in range(len(array)-1):
        if array[i] >= array[i+1] or array[i] - array[i+1] < -3:
            return False
    return True

safe = 0
for line in input:
    array = [int(x) for x in line.split()]
    for i in range(len(array)):
        sub_array = array[0:i] + array[i+1:len(array)]
        if descending(sub_array) or ascending(sub_array):
            safe += 1
            break

print(safe)

input.close()
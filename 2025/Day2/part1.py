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
    if descending(array) or ascending(array):
        safe += 1

print(safe)

input.close()
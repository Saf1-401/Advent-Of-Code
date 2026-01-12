input = open("Day10\input.txt", "r")
text = input.read()
array = text.split("\n")

trailheads = []

for i in range(len(array)):
    for j in range(len(array[i])):
        if array[i][j] == "0":
            trailheads.append((i,j))

endpoints = []

def find_trails(i,j):
    if array[i][j] == "9":
        endpoints.append((i,j))
    
    current = int(array[i][j])
    
    if i != len(array) -1 and array[i+1][j] != "." and int(array[i+1][j]) == current + 1:
        find_trails(i+1,j)
    if i != 0 and array[i-1][j] != "." and int(array[i-1][j]) == current + 1:
        find_trails(i-1,j)
    if j != len(array[i]) -1 and array[i][j+1] != "." and int(array[i][j+1]) == current + 1:
        find_trails(i,j+1)
    if j != 0 and array[i][j-1] != "." and int(array[i][j-1]) == current + 1:
        find_trails(i,j-1)

total = 0
for i in range(len(trailheads)):
    find_trails(trailheads[i][0], trailheads[i][1])
    total += len(list(set(endpoints)))
    endpoints = []

print(total)


input.close()
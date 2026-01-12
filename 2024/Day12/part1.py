input = open("Day12\input.txt", "r")
text = input.read()
array = text.split("\n")

def in_bounds(i, j):
    return (0 <= i < len(array)) and (0 <= j < len(array[i]))

def region_borders(plant, i, j):
    perimeter = 0

    if i == 0 or i != 0 and array[i-1][j] != plant:
        perimeter += 1
    if i == len(array) - 1 or i != len(array) - 1 and array[i+1][j] != plant:
        perimeter += 1
    if j == 0 or j != 0 and array[i][j-1] != plant:
        perimeter += 1
    if j == len(array[i]) - 1 or j != len(array[i]) - 1 and array[i][j+1] != plant:
        perimeter += 1
    
    return perimeter

directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
visited = []
regions = []

for i in range(len(array)):
    for j in range(len(array[i])):
        if (i,j) not in visited:
            current = array[i][j]
            sub_regions = [(i,j)]
            k = 0
            while k != len(sub_regions):
                x, y = sub_regions[k][0], sub_regions[k][1]
                visited.append((x, y))
                for x1, y1 in directions:
                    if in_bounds(x + x1, y + y1) and current == array[x + x1][y + y1] and (x + x1, y + y1) not in sub_regions:
                        sub_regions.append((x + x1, y + y1))
                k += 1
            
            regions.append(sub_regions)

perims = []

for i in range(len(regions)):
    sub_perims = []
    for i, j in regions[i]:
        sub_perims.append(region_borders(array[i][j], i, j))

    total = 0    
    for num in sub_perims:
        total += num

    perims.append(total)

total = 0 
for i in range(len(regions)):
    total += len(regions[i]) * perims[i]
print(total)


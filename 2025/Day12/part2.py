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
    
    if perimeter == 0:
        if in_bounds(i+1, j+1) and array[i+1][j+1] != plant:
            perimeter = True
        elif in_bounds(i+1, j-1) and array[i+1][j-1] != plant:
            perimeter = True
        elif in_bounds(i-1, j+1) and array[i-1][j+1] != plant:
            perimeter = True
        elif in_bounds(i-1, j-1) and array[i-1][j-1] != plant:
            perimeter = True

    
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
        if (i,j) == (8,8):
            pass
        if region_borders(array[i][j], i, j):
            sub_perims.append((i,j))
    perims.append(sub_perims)

sides = []
for i in range(len(perims)):
    
    sub_sides = 0
    perims[i].sort()
    for j in range(len(perims[i])):
        x, y = perims[i][j][0], perims[i][j][1]
        if region_borders(array[x][y], x, y) == 3:
            sub_sides += 2
        elif region_borders(array[x][y], x, y) == 4:
            sub_sides += 4
        else:
            if (x+1, y) in perims[i] and (x, y+1) in perims[i]:
                if (not in_bounds(x-1, y) or (x-1, y) not in regions[i]) and (not in_bounds(x, y-1) or (x, y-1) not in regions[i]):
                    sub_sides += 1
                if in_bounds(x+1, y+1) and (x+1, y+1) not in regions[i]:
                    sub_sides +=1
            if (x+1, y) in perims[i] and (x, y-1) in perims[i]:
                if (not in_bounds(x-1, y) or (x-1, y) not in regions[i]) and (not in_bounds(x, y+1) or (x, y+1) not in regions[i]):
                    sub_sides += 1
                if in_bounds(x+1, y-1) and (x+1, y-1) not in regions[i]:
                    sub_sides +=1
            if (x-1, y) in perims[i] and (x, y+1) in perims[i]:
                if (not in_bounds(x+1, y) or (x+1, y) not in regions[i]) and (not in_bounds(x, y-1) or (x, y-1) not in regions[i]):
                    sub_sides += 1
                if in_bounds(x-1, y+1) and (x-1, y+1) not in regions[i]:
                    sub_sides +=1
            if (x-1, y) in perims[i] and (x, y-1) in perims[i]:
                if (not in_bounds(x+1, y) or (x+1, y) not in regions[i]) and (not in_bounds(x, y+1) or (x, y+1) not in regions[i]):
                    sub_sides += 1
                if in_bounds(x-1, y-1) and (x-1, y-1) not in regions[i]:
                    sub_sides +=1
    
    sides.append(sub_sides)
   
total = 0 
for i in range(len(regions)):
    total += len(regions[i]) * sides[i]
print(total)




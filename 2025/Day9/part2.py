with open("input.txt") as f:
    arr = f.read().splitlines()

for i, item in enumerate(arr):
    arr[i] = tuple([int(x) for x in item.split(',')])

y_bound_y = {}
x_bound_x = {}

y_bound_x = {}
x_bound_y = {}

for ind in range(-1, len(arr) - 1):
    i1, j1 = arr[ind]
    i2, j2 = arr[ind+1]
    if i1 == i2:
        key = i1
        start, end = min(j1,j2), max(j1,j2)
        bound1 = y_bound_y
        bound2 = y_bound_x
        
    elif j1 == j2:
        key = j1
        start, end = min(i1,i2), max(i1,i2)
        bound1 = x_bound_x
        bound2 = x_bound_y
    
    for i in range(start, end + 1):
        bound1.setdefault(i, []).extend([key])
        
    bound2.setdefault(key, []).extend([(start, end)])

for y in y_bound_y:
    y_bound_y[y].sort()

bounds = []
def in_bounds(x, y):
    if (x,y) in bounds: return True
    count = 0
    bound = y_bound_y[y]
    for i in bound:
        if i > x: count += 1
    if count % 2 == 1: 
        bounds.append((x,y))
    return count % 2 == 1

def crossed(start_x, end_x, start_y, end_y):
    for x, y_ranges in y_bound_x.items():
        if start_x < x < end_x:
            for y1, y2 in y_ranges:
                if max(y1, start_y) < min(y2, end_y):
                    return True

    for y, x_ranges in x_bound_y.items():
        if start_y < y < end_y:
            for x1, x2 in x_ranges:
                if max(x1, start_x) < min(x2, end_x):
                    return True

    return False

coords = []
max_val = 0
for ind1 in range(len(arr) - 1):
    i1, j1 = arr[ind1]
    for ind2 in range(ind1+1, len(arr)):
        i2, j2 = arr[ind2]
        start_x, end_x, start_y, end_y = min(i1,i2), max(i1,i2), min(j1,j2), max(j1,j2)
        out = False

        area = (end_x - start_x + 1) * (end_y - start_y + 1)
        if max_val >= area:
            continue

        x = (start_x + end_x) //2
        y = (start_y + end_y) //2

        if not crossed(start_x, end_x, start_y, end_y):
            max_val = (abs(i2-i1)+1) * (abs(j2-j1)+1)
            coords = [(i1,j1),(i2,j2)]

print(max_val)

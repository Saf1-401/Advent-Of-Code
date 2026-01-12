with open("input.txt") as f:
    arr = f.read().splitlines()

i,j = (0,arr[0].find('S'))
visited = {}

def timelines(i,j):
    if i+1 >= len(arr):
        count = 1

    elif (i,j) in visited:
        return visited.get((i,j))
    else:
        if arr[i+1][j] == '^':
            count = timelines(i+1, j-1) + timelines(i+1, j+1)
        else:
            count = timelines(i+1, j)

    visited.update({(i,j):count})
    
    return count
    
    

print(timelines(i,j))
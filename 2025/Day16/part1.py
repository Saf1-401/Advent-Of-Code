from heapq import heappush, heappop

input = open("Day16\input.txt", "r")
text = input.read()
array = text.split("\n")

start = end = None

for i in range(len(array)):
    for j in range(len(array[0])):
        if array[i][j] == "S":
            start = (i,j)
        elif array[i][j] == "E":
            end = (i,j)

rows, cols = len(array), len(array[0])

def in_bounds(i, j):
    return 0 <= i < rows and 0 <= j < cols and array[i][j] != "#"

def min_score():
    directions = [(0,1), (1,0), (0,-1), (-1,0)]
    direction = 0 
    
    pq = []
    heappush(pq, (0, start[0], start[1], direction))
    visited = set()
    

    while len(pq) != 0:
        score, i, j, direction = heappop(pq)
        if (i, j, direction) not in visited:
            visited.add((i, j, direction))

            if (i, j) == end:
                return score
            
            i_dir, j_dir = directions[direction]
            i_move, j_move = i + i_dir, j + j_dir

            if in_bounds(i_move, j_move):
                heappush(pq, (score + 1, i_move, j_move, direction))
            heappush(pq, (score + 1000, i, j, (direction + 1) % 4))
            heappush(pq, (score + 1000, i, j, (direction - 1) % 4))


print(min_score())
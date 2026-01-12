from heapq import heappush, heappop

with open("Day18\input.txt", "r") as file:
    lines = file.read().splitlines()

array = [(int(line.split(",")[0]), int(line.split(",")[1])) for line in lines]
size = 71

def create_map(size, sub_array):
    mem_map = [["." for j in range(size)] for i in range(size)]
    for i, j in sub_array:
        mem_map[j][i] = "#"
    return mem_map

rows, cols = size, size

def in_bounds(i, j, mem_map):
        return 0 <= i < rows and 0 <= j < cols and mem_map[i][j] != "#"

def min_score():
    
    pq = []
    heappush(pq, (0, 0, 0))
    visited = set()

    while len(pq) != 0:
        score, i, j = heappop(pq)
        if (i, j) not in visited:
            visited.add((i, j))

            if (i, j) == (len(mem_map)-1, len(mem_map)-1):
                return score
            

            if in_bounds(i+1, j, mem_map):
                heappush(pq, (score + 1, i+1, j))
            if in_bounds(i-1, j, mem_map):
                heappush(pq, (score + 1, i-1, j))
            if in_bounds(i, j+1, mem_map):
                heappush(pq, (score + 1, i, j+1))
            if in_bounds(i, j-1, mem_map):
                heappush(pq, (score + 1, i, j-1))
    return False

sub_array = []
low = 0
high = len(array)-1
while high != low:
    mem_map = create_map(size, sub_array)
    mid = (high+low)//2
    
    if min_score():
        low = len(sub_array) + 1
    else:
        high = len(sub_array) - 1

    sub_array = array[:mid]

print(array[low])

    
    


        
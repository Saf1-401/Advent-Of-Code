from heapq import heappush, heappop

with open("Day20\input.txt", "r") as file:
    lines = file.read().splitlines()

start = end = None
racetrack = []
for i in range(len(lines)):
    row = []
    for j in range(len(lines[i])):
        row.append(lines[i][j])
        if lines[i][j] == 'S':
            start = i,j
        elif lines[i][j] == 'E':
            end = i,j
    racetrack.append(row)



rows, cols = len(lines), len(lines[0])

def in_bounds(i, j):
    return 0 <= i < rows-1 and 0 <= j < cols-1 and lines[i][j] != "#"

def cheat_bounds(i,j):
    return 0 <= i < rows-1 and 0 <= j < cols-1

def min_score():

    pq = []
    heappush(pq, (0, start[0], start[1]))
    path = []
    

    while len(pq) != 0:
        score, i, j = heappop(pq)
        if (i, j) not in path:
            path.append((i,j))
            racetrack[i][j] = score


            if (i, j) == end:
                return path
            
            if in_bounds(i+1, j):
                heappush(pq, (score + 1, i+1, j))
            if in_bounds(i-1, j):
                heappush(pq, (score + 1, i-1, j))
            if in_bounds(i, j+1):
                heappush(pq, (score + 1, i, j+1))
            if in_bounds(i, j-1):
                heappush(pq, (score + 1, i, j-1))
    return False


path = min_score()

savings = {}
for i, j in path:
    # Define all possible 2-step neighbors to check
    neighbors = [
        (i + 2, j),      # Two steps down
        (i + 1, j + 1),  # Diagonal down-right
        (i + 1, j - 1),  # Diagonal down-left
        (i - 1, j + 1),  # Diagonal up-right
        (i - 1, j - 1),  # Diagonal up-left
        (i - 2, j),      # Two steps up
        (i, j + 2),      # Two steps right
        (i, j - 2)       # Two steps left
    ]

    for x, y in neighbors:
        # Check bounds and obstacles
        if cheat_bounds(x, y) and racetrack[x][y] != "#":
            delta = racetrack[x][y] - racetrack[i][j] - 2  # Calculate saving
            if delta > 0:  # Only consider positive savings
                savings[delta] = savings.get(delta, 0) + 1

total = 0
for key in savings:
    if key >= 100:
        total += savings[key]

print(total)

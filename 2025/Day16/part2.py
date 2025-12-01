from heapq import heappush, heappop
from collections import deque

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

directions = [(0,1), (1,0), (0,-1), (-1,0)]
memo = {}
def min_score():
    direction = 0 
    
    pq = []
    heappush(pq, (0, start[0], start[1], direction))
    visited = set()
    

    while len(pq) != 0:
        score, i, j, direction = heappop(pq)
        
        if (i, j, direction) not in visited:
            visited.add((i, j, direction))
            memo.update({(i, j, direction): score})
            # if (i, j) == end:
            #     return score
            i_dir, j_dir = directions[direction]
            i_move, j_move = i + i_dir, j + j_dir

            if in_bounds(i_move, j_move):
                heappush(pq, (score + 1, i_move, j_move, direction))
            heappush(pq, (score + 1000, i, j, (direction + 1) % 4))
            heappush(pq, (score + 1000, i, j, (direction - 1) % 4))


min_score()

end_score = float('inf')
end_details = None
for i in range(4):
    if memo.get((end[0],end[1],i)) < end_score:
        end_score = memo.get((end[0],end[1],i))
        end_details = (end_score, end[0],end[1],i)

visited = []
visited.append(start)
visited.append(end)
adj = deque()
adj.append(end_details)
while len(adj) != 0:
    score, i, j, direction = adj.popleft()
    if (i,j) != start:
        i_dir, j_dir = directions[direction]
        i_move, j_move = i - i_dir, j - j_dir
        if memo.get((i_move, j_move, direction)) and memo.get((i_move, j_move, direction)) == score - 1:
            visited.append((i_move, j_move))
            adj.append((score-1, i_move, j_move, direction))

        i_dir, j_dir = directions[(direction + 1) % 4]
        i_move, j_move = i - i_dir, j - j_dir
        if memo.get((i_move, j_move, (direction + 1) % 4)) and memo.get((i_move, j_move, (direction + 1) % 4)) == score - 1001:
            visited.append((i_move, j_move))
            adj.append((score-1001, i_move, j_move, (direction + 1) % 4))
        
        i_dir, j_dir = directions[(direction - 1) % 4]
        i_move, j_move = i - i_dir, j - j_dir
        if memo.get((i_move, j_move, (direction - 1) % 4)) and memo.get((i_move, j_move, (direction - 1) % 4)) == score - 1001:
            visited.append((i_move, j_move))
            adj.append((score-1001, i_move, j_move, (direction - 1) % 4))


print(len(set(visited)))

from heapq import heappush, heappop

with open("Day21\sample.txt", "r") as file:
    lines = file.read().splitlines()

num_pad = [
        ['7', '8', '9'],
        ['4', '5', '6'],
        ['1', '2', '3'],
        ['_', '0', 'A']
    ]

num_dict = {
    "A": (3,2),
    '0': (3,1),
    '1': (2,0),
    '2': (2,1),
    '3': (2,2),
    '4': (1,0),
    '5': (1,1),
    '6': (1,2),
    '7': (0,0),
    '8': (0,1),
    '9': (0,2)
}

dir_pad = [
    ['_', '^', 'A'],
    ['<', 'v', '>']
]
dir_dict = {
    "A": (0,2),
    "^": (0,1),
    "<": (1,0),
    "v": (1,1),
    ">": (1,2)
}
dir_find_dict = {
    (0,1): ">",
    (0,-1): "<",
    (1,0): "v",
    (-1,0): "^",
    
}

dir_priority_dict = {
    "<" : 1,
    "v" : 2,
    "^" : 3,
    ">" : 4
}

def in_bounds(i, j, pad):
    return 0 <= i < len(pad) and 0 <= j < len(pad[0]) and pad[i][j] != '_'

def min_path(pad, start, end):
    pq = [(0, [], start[0], start[1], (0, 0), [])]
    visited = set()

    while pq:
        score, priority, i, j, direction, path = heappop(pq)
        
        if (i, j, tuple(path)) in visited:
            continue
        visited.add((i, j, tuple(path)))

        if (i, j) == end:
            return path

        for d in dir_find_dict.keys():
            i_move, j_move = i + d[0], j + d[1]
            if in_bounds(i_move, j_move, pad) and (i_move, j_move) not in visited:
                turn_cost = 1000 if direction != (0, 0) and direction != d else 0
                new_path = path + [dir_find_dict[d]]
                new_priority = priority+[dir_priority_dict[dir_find_dict[d]]]
                heappush(pq, (score + 1 + turn_cost, new_priority, i_move, j_move, d, new_path))
    



def num_sequence(code, current = (3,2)):
    sequence = []
    for char in code:
        sequence += min_path(num_pad, current, num_dict[char])+ ["A"]
        current = num_dict[char]
    return "".join(sequence)

def dir_sequence(sequence, iter):

    for _ in range(iter):
        new_sequence = []
        current = (0,2)
        for char in sequence:
            new_sequence += min_path(dir_pad, current, dir_dict[char])+ ["A"]
            current = dir_dict[char]
        sequence = new_sequence

    return "".join(sequence)

total = 0
for code in lines:

    sequence = dir_sequence(num_sequence(code), 4)

    print(len(sequence))

    total += len(sequence) * int(code[0:3])

print(total)
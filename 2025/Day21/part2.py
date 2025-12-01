from heapq import heappush, heappop

with open("Day21/input.txt", "r") as file:
    lines = file.read().splitlines()

num_pad = [
    ['7', '8', '9'],
    ['4', '5', '6'],
    ['1', '2', '3'],
    ['_', '0', 'A']
]
num_dict = {char: (i, j) for i, row in enumerate(num_pad) for j, char in enumerate(row) if char != '_'}

dir_pad = [
    ['_', '^', 'A'],
    ['<', 'v', '>']
]
dir_dict = {char: (i, j) for i, row in enumerate(dir_pad) for j, char in enumerate(row) if char != '_'}

dir_find_dict = {(0, 1): ">", (0, -1): "<", (1, 0): "v", (-1, 0): "^"}
dir_priority_dict = {"<": 1, "v": 2, "^": 3, ">": 4}

def in_bounds(i, j, pad):
    return 0 <= i < len(pad) and 0 <= j < len(pad[0]) and pad[i][j] != '_'

def min_path(pad, start, end):
    pq = [(0, [], *start, (0, 0), [])] 
    visited = set()

    while pq:
        score, priority, i, j, direction, path = heappop(pq)

        if (i, j, tuple(path)) in visited:
            continue
        visited.add((i, j, tuple(path)))

        if (i, j) == end:
            return path

        for di, dj in dir_find_dict.keys():
            ni, nj = i + di, j + dj
            if in_bounds(ni, nj, pad) and (ni, nj) not in visited:
                turn_cost = 1000 if direction != (0, 0) and direction != (di, dj) else 0
                new_path = path + [dir_find_dict[(di, dj)]]
                new_priority = priority + [dir_priority_dict[dir_find_dict[(di, dj)]]]
                heappush(pq, (score + 1 + turn_cost, new_priority, ni, nj, (di, dj), new_path))
    return []

memo = {}

def calculate_total(start, sequence, iter):
    if iter == 0:
        return len(sequence)

    total = 0
    current = start

    for char in sequence:
        if (current, char, iter) in memo:
            total += memo[(current, char, iter)]
        else:
            new_sequence = min_path(dir_pad, current, dir_dict[char]) + ["A"]
            subtotal = calculate_total((0, 2), new_sequence, iter - 1)
            total += subtotal
            memo[(current, char, iter)] = subtotal

        current = dir_dict[char]

    return total

def num_sequence(code, current=(3, 2)):
    sequence = []
    for char in code:
        sequence += min_path(num_pad, current, num_dict[char]) + ["A"]
        current = num_dict[char]
    return sequence


total = 0
iter = 25
for code in lines:
    sequence = num_sequence(code)
    total += calculate_total((0, 2), sequence, iter) * int(code[:3])

print(total)

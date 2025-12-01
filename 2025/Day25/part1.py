with open("Day25/input.txt", "r") as file:
    items = file.read().split("\n\n")

for i, item in enumerate(items):
    items[i] = item.split("\n")

[print(item) for item in items]

locks = []
keys = []
for item in items:
    if item[0] == "#####":
        lock = [0,0,0,0,0]
        for line in item[1:]:
            for i, char in enumerate(line):
                if char  == "#":
                    lock[i] += 1
        locks.append(lock)
    else:
        key = [0,0,0,0,0]
        for line in item[0:-1]:
            for i, char in enumerate(line):
                if char  == "#":
                    key[i] += 1
        keys.append(key)

total = 0
for lock in locks:
    for key in keys:
        valid = True
        for i in range(len(lock)):
            if lock[i]+key[i] > 5:
                valid = False
                break
        if valid == True:
            total += 1

print(total)


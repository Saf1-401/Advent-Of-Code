with open("input.txt") as f:
    program = f.readline()
pattern = {'o':1,'y':2,'g':3,'b':4,'v':5,'r':6}
program = sorted(program, key=lambda colour: pattern[colour], reverse=True)
dist = 0
curr = 0
for colour in program:
    if pattern[colour] > curr:
        dist += pattern[colour] - curr
    else:
        dist += len(pattern)-curr + pattern[colour]
    curr = pattern[colour]

print(dist)
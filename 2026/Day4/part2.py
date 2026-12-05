with open("input.txt") as f:
    code = "".join(line.strip() for line in f)

total = 0

match = False
seq = []
while not match and len(seq) < len(code):
    seq.append(code[len(seq)])
    subs = []
    for i in range(0,len(code)):
        if seq[i%len(seq)] == '?' and code[i] != '?':
            seq[i%len(seq)] = code[i]
            subs.append(i%len(seq))
        if code[i] != '?' and code[i] != seq[i%len(seq)]:
            break
    else:
        match = True
        total += len(seq)
    
    for ind in subs:
        seq[ind] = '?'
print(total)
with open("input.txt") as f:
    codes = [line for line in f.read().splitlines()]

total = 0
for code in codes:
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
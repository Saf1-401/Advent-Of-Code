with open("input.txt") as f:
    arr = f.read().splitlines()

outs = {}
for item in arr:
    item = item.split(" ")
    outs.setdefault(item[0][0:3], []).extend(item[1:])

visited = {}

def dfs(cable, goal, flag1, flag2):
    if cable == goal:
        if flag1 and flag2:
            return 1  
        else: return 0
    
    elif (cable, flag1, flag2) in visited:
        return visited[(cable, flag1, flag2)]
    else:
        count = 0
        for out in outs.get(cable, []):
            new_flag1 = flag1 or (out == 'dac')
            new_flag2 = flag2 or (out == 'fft')
            count += dfs(out, goal, new_flag1, new_flag2)

    visited[(cable, flag1, flag2)] = count
    return count

print(dfs('svr', 'out', False, False))

    




input = open("Day15\input.txt", "r")
text = input.read()
array = text.split("\n\n")

warehouse = array[0].split("\n")
move = array[1].strip().replace("\n", "")

wh_map = []
current = None 
for i in range(len(warehouse)):
    row = []
    for j in range(len(warehouse[i])):
        if warehouse[i][j] == "@":
            current = (i,j*2)
            row.append("@")
            row.append(".")
        elif warehouse[i][j] == "O":
            row.append("[")
            row.append("]")
        else:
            row.append(warehouse[i][j])
            row.append(warehouse[i][j])

    wh_map.append(row)

def direction(str):
    if str == "^":
        return (-1,0)
    elif str ==">":
        return (0,1)
    elif str == "v":
        return (1,0)
    elif str == "<":
        return (0,-1)
    
for i in range(len(move)):
    i_dir, j_dir = direction(move[i])
    i_init, j_init = current[0], current[1]
    i_move, j_move = i_init + i_dir, j_init + j_dir
    if wh_map[i_move][j_move] == ".":
        current = (i_move, j_move)
        wh_map[i_move][j_move] = "@"
        wh_map[i_init][j_init] = "."
    elif (wh_map[i_move][j_move] == "[" or wh_map[i_move][j_move] == "]") and j_dir:
        pos = []
        while wh_map[i_move][j_move] == "[" or wh_map[i_move][j_move] == "]":
            pos.append((i_move, j_move))
            j_move += j_dir
        if wh_map[i_move][j_move] == ".":
            while len(pos) != 0:
                i_O, j_O = pos[-1][0], pos[-1][1]
                wh_map[i_O][j_O+j_dir] = wh_map[i_O][j_O]
                wh_map[i_O][j_O] = "."
                pos.pop(-1)

            wh_map[i_init][j_init] = "."
            wh_map[i_init][j_init+j_dir] = "@"
            current = (i_init,j_init+j_dir)

    elif (wh_map[i_move][j_move] == "[" or wh_map[i_move][j_move] == "]") and i_dir:
        adj = [(i_move,j_move)]
        checked = []
        moveable = True
        while moveable == True and len(adj) != 0:
            i_O, j_O = adj[0][0], adj[0][1]
            if wh_map[i_O][j_O] == "[" and (i_O, j_O+1) not in checked and (i_O, j_O+1) not in adj:
                adj.append((i_O, j_O+1))
            elif wh_map[i_O][j_O] == "]" and (i_O, j_O-1) not in checked and (i_O, j_O-1) not in adj:
                adj.append((i_O, j_O-1))
            
            if wh_map[i_O+i_dir][j_O] == "[" or wh_map[i_O+i_dir][j_O] == "]" and (i_O+i_dir, j_O) not in checked and (i_O+i_dir, j_O) not in adj:
                adj.append((i_O+i_dir, j_O))
            elif wh_map[i_O+i_dir][j_O] == "#":
                moveable = False
    
            checked.append((i_O, j_O))
            adj.pop(0)
        
        if moveable == True:
            if i_dir == -1:
                checked.sort(reverse=True)
            else:
                checked.sort()
            while len(checked) != 0:
                i_O, j_O = checked[-1][0], checked[-1][1]
                wh_map[i_O+i_dir][j_O] = wh_map[i_O][j_O]
                wh_map[i_O][j_O] = "."
                checked.pop(-1)
            
            wh_map[i_init][j_init] = "."
            wh_map[i_init+i_dir][j_init] = "@"
            current = (i_init+i_dir,j_init)


total = 0
for i in range(len(wh_map)):
    for j in range(len(wh_map[i])):
        if wh_map[i][j] == "[":
            total += 100 * i + j

print(total)
    
 

input.close()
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
            current = (i,j)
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
    if i == 70:
        pass
    i_dir, j_dir = direction(move[i])
    i_init, j_init = current[0], current[1]
    i_move, j_move = i_init + i_dir, j_init + j_dir
    if wh_map[i_move][j_move] == ".":
        current = (i_move, j_move)
        wh_map[i_move][j_move] = "@"
        wh_map[i_init][j_init] = "."
    elif wh_map[i_move][j_move] == "O":
        while wh_map[i_move][j_move] == "O":
            i_move += i_dir
            j_move += j_dir
        if wh_map[i_move][j_move] == ".":
            wh_map[i_move][j_move] = "O"
            current = (i_init+i_dir, j_init+j_dir)
            wh_map[i_init+i_dir][j_init+j_dir] = "@"
            wh_map[i_init][j_init] = "."

total = 0
for i in range(len(wh_map)):
    for j in range(len(wh_map[i])):
        if wh_map[i][j] == "O":
            total += 100 * i + j

print(total)
    
 

input.close()
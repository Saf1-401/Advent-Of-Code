with open("Day23/input.txt", "r") as file:
    lines = file.read().splitlines()

node_dict = {}
for line in lines:
    node_dict.update({line[0:2]: sorted(node_dict.get(line[0:2], []) + [line[3:5]])})
    node_dict.update({line[3:5]: sorted(node_dict.get(line[3:5], []) + [line[0:2]])})

total = 0
threes = set()
for key in node_dict:
    for i, node1 in enumerate(node_dict[key][:len(node_dict[key])-1]):
        for node2 in node_dict[key][i+1:len(node_dict[key])]:
            if ('t' == node1[0] or 't' == node2[0] or 't' == key[0]) and (node1 in node_dict[node2]):
                threes.add(tuple(sorted((key, node1, node2))))

print(len(threes))

with open("Day23/sample.txt", "r") as file:
    lines = file.read().splitlines()

node_dict = {}
for line in lines:
    node_dict.update({line[0:2]: node_dict.get(line[0:2], []) + [line[3:5]]})
    node_dict.update({line[3:5]: node_dict.get(line[3:5], []) + [line[0:2]]})

all_max = []
for key, val in node_dict.items():
    current_max = [key]
    for node in val:
        if all(elem in node_dict[node] for elem in current_max):
            current_max.append(node)
    all_max.append(current_max)

print(sorted(max(all_max, key=len)))
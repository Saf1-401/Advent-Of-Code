lights = {}
with open("input.txt") as f:
    for connection in f.read().splitlines():
        connection = connection.split('-')
        connection[1] = connection[1].split(',')
        for light in connection[1]:
            lights.setdefault(connection[0],[]).append(light)
            lights.setdefault(light,[]).append(connection[0])

corners = []
for key in lights.keys():
    if len(lights[key]) == 2:
        corners.append(key)
        if len(corners) == 4:
            break

# found distance to points '1' and '2' from the corners which were mapped between
# (0,0) and (40,40). Afterwards, flipped x and y, and translated to map to real
# coordinates
start = corners[0]
visited = {start:0}
q = [start]
while q:
    light = q.pop(0)
    if light == '1': break
    for next_light in lights[light]:
        if next_light not in visited:
            visited[next_light] = visited[light]+1
            q.append(next_light)


print(visited[light])

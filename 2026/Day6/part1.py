lights = {}
with open("input.txt") as f:
    for connection in f.read().splitlines():
        connection = connection.split('-')
        connection[1] = connection[1].split(',')
        for light in connection[1]:
            lights.setdefault(connection[0],[]).append(light)
            lights.setdefault(light,[]).append(connection[0])

corner = None
for key in lights.keys():
    if len(lights[key]) == 2:
        corner = key
        break

visited = {corner}
q = [corner]
for _ in range(int(len(lights)**(1/2)-1)):
    next_q = []
    while q:
        light = q.pop()
        for next_light in lights[light]:
            if next_light not in visited:
                visited.add(next_light)
                next_q.append(next_light)

    q = next_q

print(next_q[len(next_q)//2])

with open("sample.txt") as f:
    arr = f.read().splitlines()

for i, item in enumerate(arr):
    arr[i] = tuple([int(x) for x in item.split(',')])

dists = []
for ind1 in range(len(arr) - 1):
    i1, j1 = arr[ind1]
    for ind2 in range(ind1+1, len(arr)):
        i2, j2 = arr[ind2]
        dist = (abs(i2-i1)+1) * (abs(j2-j1)+1)
        dists.append((dist,ind1,ind2))

dists.sort()

print(dists[-1][0])

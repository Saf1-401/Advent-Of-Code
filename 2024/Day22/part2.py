from collections import deque

with open("Day22/input.txt", "r") as file:
    lines = file.read().splitlines()

def next_secret(num):
    mod = 16777216
    num ^= (num * 64) % mod
    num ^= (num // 32) % mod
    num ^= (num * 2048) % mod
    
    return num

total = 0
costs = {}

for num in lines:
    new_num = num
    array = deque()
    dig1 = int(str(num)[-1])
    
    for _ in range(2000):
        new_num = next_secret(int(new_num))
        dig2 = int(str(new_num)[-1])
        array.append((dig2 - dig1, dig2))
        dig1 = dig2

        if len(array) == 4:
            sequence = array[0][0], array[1][0], array[2][0], array[3][0]
            if costs.get(sequence):
                cost, found_num = costs.get(sequence)
                if found_num != num:
                    costs.update({sequence: (dig1+cost, num)})
            else:
                costs[sequence] = (dig1, num)
            
            array.popleft()


print(costs[max(costs, key = costs.get)][0])





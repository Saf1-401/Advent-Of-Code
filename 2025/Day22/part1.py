with open("Day22/sample.txt", "r") as file:
    lines = file.read().splitlines()

def next_secret(num, iter):
    mod = 16777216
    for _ in range(iter):
        print(num)
        num ^= (num * 64) % mod
        num ^= (num // 32) % mod
        num ^= (num * 2048) % mod
    return num

total = 0
for num in lines:
    total += next_secret(int(num),10)

print(total)
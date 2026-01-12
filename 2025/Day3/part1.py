with open("input.txt") as f:
    arr = f.read().splitlines()

total = 0
for num in arr:
    largest = ""
    maxim = 0
    ind = 0
    for i,digit in enumerate(num[0:-1]):
        if int(digit) > maxim:
            maxim = int(digit)
            ind = i
        if maxim == 9: break
    largest += str(maxim)
    maxim = 0
    for digit in num[ind+1:len(num)]:
        if int(digit) > maxim:
            maxim = int(digit)
            ind = i
        if maxim == 9: break
    largest += str(maxim)
    total += int(largest)

print(total)
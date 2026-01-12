with open("input.txt") as f:
    arr = f.read().splitlines()

total = 0
for num in arr:
    largest = ""
    maxim = 0
    ind = -1
    end = 12
    while end:
        for i,digit in enumerate(num[ind+1:len(num)-end+1]):
            if int(digit) > maxim:
                maxim = int(digit)
                max_ind = ind + 1 + i
            if maxim == 9: break
        largest += str(maxim)
        maxim = 0
        end -= 1
        ind = max_ind
    total += int(largest)

print(total)
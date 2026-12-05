with open("input.txt") as f:
    buttons = [button.strip('[]') for button in f.read().split(' ')]

seen = set()
nums = [0]
turns = 0
while turns != 3:
    new_nums = [] 
    while nums:
        num = nums.pop()
        for button in buttons:
            if button[0] == 'o':
                new = int(format(num, 'o'))
            elif button[0] == 'b':
                new = num // 10
            elif button[0] == '*':
                new = num * int(button[1:])
            elif button[0] == '/':
                new = num // int(button[1:])
            elif '-' in button:
                a,b = button.split('->')
                temp = list(str(num))
                for i, char in enumerate(temp):
                    if char == a:
                        temp[i] = b
                new = int("".join(temp))
            else:
                if num == 0:
                    new = int(button)
                else:
                    new = int(str(num)+button)

            if not new in seen and new != 0:
                seen.add(new)
                new_nums.append(new)
    turns += 1
    nums = new_nums

print(sum(seen))
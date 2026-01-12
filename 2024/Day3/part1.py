import re

input = open("sample.txt", "r")
text = input.read()
muls = re.findall("mul\([0-9]{1,3},[0-9]{1,3}\)", text)

total = 0
for mul in muls:
    nums = (mul.split(','))
    num1 = int(re.findall("[0-9]+", nums[0])[0])
    num2 = int(re.findall("[0-9]+", nums[1])[0])
    total += num1 * num2

print(total)

input.close()
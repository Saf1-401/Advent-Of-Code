import re

input = open("input.txt", "r")
text = input.read()
muls_array = re.split("don't\(\)", text)

def calculate_total(text):
    sub_total = 0
    muls = re.findall("mul\([0-9]{1,3},[0-9]{1,3}\)", text)
    if muls != []:
        for i in range(len(muls)):
            nums = (muls[i].split(','))
            num1 = int(re.findall("[0-9]+", nums[0])[0])
            num2 = int(re.findall("[0-9]+", nums[1])[0])
            sub_total += num1 * num2
    return sub_total

total = 0
for muls in muls_array:
    if muls == muls_array[0]:
        total += calculate_total(muls)
    
    elif "do()" in muls:
        enabled = muls.split('do()',1)
        total += calculate_total(enabled[-1])
    
print(total)
input.close()

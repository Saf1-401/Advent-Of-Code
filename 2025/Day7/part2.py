import re
import itertools

input = open("Day7\input.txt", "r")
text = input.read()
array = re.split("[:\n]", text)
print(array)

total = 0 
operations = ['+','*', "|"]
for i in range(0, len(array)-1, 2):
    operands = array[i+1].split()
    combinations = list(itertools.product(operations, repeat=len(operands)-1))
    for j in range(len(combinations)): 
        combinations[j] = ''.join(combinations[j])    

    for l in range(len(combinations)):
        sub_total = 0
        for k in range(len(operands)):
            if k == 0:
                sub_total += int(operands[k])
            else:
                if combinations[l][k-1] == "+":
                    sub_total += int(operands[k])
                elif combinations[l][k-1] == "*":
                    sub_total *= int(operands[k])
                elif combinations[l][k-1] == "|":
                    sub_total = int(str(sub_total) + operands[k])

        if int(array[i]) == sub_total:
            total += sub_total
            break
        


    

print(total)
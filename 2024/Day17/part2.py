input = open("Day17\input.txt", "r")
text = input.read()
array = text.split("\n")


A = int(array[0].split(":")[1])
B = int(array[1].split(":")[1])
C = int(array[2].split(":")[1])

pointer = 0
program = [int(nums) for nums in (array[4].split(":")[1].split(","))]

answer = []
def combo(num):
    match num:
        case 4:
            return A
        case 5:
            return B
        case 6:
            return C
        case _:
            return num
        
def adv(num):
    global A, B, C, pointer
    A = int(A / 2**combo(num))
    pointer += 2
def bxl(num):
    global A, B, C, pointer
    B = B ^ num
    pointer += 2
def bst(num):
    global A, B, C, pointer
    B = combo(num) % 8
    pointer += 2
def jnz(num):
    global A, B, C, pointer
    if A != 0: pointer = num 
    else: pointer+=2
def bxc(num):
    global A, B, C, pointer
    B = B^C
    pointer += 2
def out(num):
    global A, B, C, pointer
    answer.append(combo(num) % 8)
    pointer += 2
def bdv(num):
    global A, B, C, pointer
    B = int(A / 2**combo(num))
    pointer += 2
def cdv(num):
    global A, B, C, pointer
    C = int(A / 2**combo(num))
    pointer += 2

def instructions(opcode, num):
    match opcode:
        case 0:
            return adv(num)
        case 1:
            return bxl(num)
        case 2:
            return bst(num)
        case 3:
            return jnz(num)
        case 4:
            return bxc(num)
        case 5:
            return out(num)
        case 6:
            return bdv(num)
        case 7:
            return cdv(num)

def run():
    global pointer
    while pointer < len(program):
        instructions(program[pointer], program[pointer+1])

def adjust(num):
    global A,B,C, pointer, answer
    for i in range(len(program)-1,-1,-1):
        for j in range(0,9):
            A = num + 8**i * j 
            B = 0
            C = 0
            pointer = 0
            answer = []
            run()
            if answer[i] == program[i]  :
                num = num + 8**i * j 
                break
    return answer, num


answer, current_A = adjust(8**15)

while answer != program:
    for i in range(len(program)):
        if program[i] != answer[i]:
            current_A += 8**i
            A = current_A
            B = 0
            C = 0
            pointer = 0
            answer = []
            run()
            
A = current_A
B = 0
C = 0
pointer = 0
answer = []
print(A)
run()
print(",".join(str(x) for x in answer))

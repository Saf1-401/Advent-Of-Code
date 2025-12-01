with open("Day17\\input.txt", "r") as file:
    lines = file.read().splitlines()

# Extract A, B, C values
A, B, C = (int(line.split(":")[1]) for line in lines[:3])

# Parse the program instructions
program = list(map(int, lines[4].split(":")[1].split(",")))

pointer = 0
answer = []

def combo(num):
    return {4: A, 5: B, 6: C}.get(num, num)

def advance_pointer(step=2):
    global pointer
    pointer += step

def adv(num):
    global A
    A //= 2 ** combo(num)
    advance_pointer()

def bxl(num):
    global B
    B ^= num
    advance_pointer()

def bst(num):
    global B
    B = combo(num) % 8
    advance_pointer()

def jnz(num):
    global pointer
    pointer = num if A != 0 else pointer + 2

def bxc(num):
    global B, C
    B ^= C
    advance_pointer()

def out(num):
    answer.append(combo(num) % 8)
    advance_pointer()

def bdv(num):
    global B
    B = A // 2 ** combo(num)
    advance_pointer()

def cdv(num):
    global C
    C = A // 2 ** combo(num)
    advance_pointer()

operations = {
    0: adv, 1: bxl, 2: bst, 3: jnz,
    4: bxc, 5: out, 6: bdv, 7: cdv
}

def instructions(opcode, num):
    operations[opcode](num)

def run():
    global pointer
    while pointer < len(program):
        instructions(program[pointer], program[pointer + 1])

def adjust(num):
    global A, B, C, pointer, answer
    for i in range(len(program) - 1, -1, -1):
        for j in range(9):
            A = num + 8 ** i * j
            B = C = pointer = 0
            answer = []
            run()
            if answer[i] == program[i]:
                num += 8 ** i * j
                break
    return answer, num

answer, current_A = adjust(8 ** 15)

while answer != program:
    for i, val in enumerate(program):
        if val != answer[i]:
            current_A += 8 ** i
            A = current_A
            B = C = pointer = 0
            answer = []
            run()

A = current_A
B = C = pointer = 0
answer = []

print(A)
run()
print(",".join(map(str, answer)))

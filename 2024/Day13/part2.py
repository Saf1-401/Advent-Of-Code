import sympy as sp

input = open("Day13\input.txt", "r")
text = input.read()
array = text.split("\n")

i = 0
while i != len(array):
    if "+" in array[i]:
        array[i] = array[i].split("+")
    elif "=" in array[i]:
        array[i] = array[i].split("=")
    elif "" in array[i]:
        array.pop(i)
        i-=1
    i+=1

total = 0
for i in range(0, len(array), 3):
    y1, y2, y3 =  int(array[i][2]), int(array[i+1][2]), int(array[i+2][2]) + 10000000000000
    x1, x2, x3 = int(array[i][1].split(",")[0]), int(array[i+1][1].split(",")[0]), int(array[i+2][1].split(",")[0]) + 10000000000000
    a, b = sp.symbols('a b')
    
    eq1 = sp.Eq(x1*a + x2*b, x3)
    eq2 = sp.Eq(y1*a + y2*b, y3)

    sol = sp.solve((eq1, eq2), (a, b))
    if sol[a]%1 == 0 and sol[b]%1 == 0:
        total += sol[a]*3 + sol[b]



print(total)


input.close()
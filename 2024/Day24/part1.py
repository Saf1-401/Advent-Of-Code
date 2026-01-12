import operator
with open("Day24/input.txt", "r") as file:
    vals, eqs = file.read().split("\n\n")
    vals = vals.split("\n")
    eqs = eqs.split("\n")

wires = {val[0:3]: int(val[-1]) for val in vals}

gates = {}
for eq in eqs:
    if 'XOR' in eq:
        op = operator.xor
    elif 'OR' in eq:
        op = operator.or_
    elif 'AND' in eq:
        op = operator.and_
    
    gates[eq[-3:]] = (eq[0:3], eq[-10:-7], op)

def get_wires(wire):
    if wire in wires.keys():
        return wires[wire]
    (A,B,op) = gates[wire]
    return op(get_wires(A),get_wires(B))
    
for wire in gates:
    wires[wire] = get_wires(wire)

ordered = sorted(wires, reverse = True)
binary = ''.join(str(wires[wire]) for wire in ordered if wire[0] == 'z')

num = int(binary, 2)
print(num)
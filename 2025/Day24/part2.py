import operator
with open("Day24/input copy.txt", "r") as file:
    vals, eqs = file.read().split("\n\n")
    vals = vals.split("\n")
    eqs = eqs.split("\n")

wires = {val[0:3]: int(val[-1]) for val in vals}
eqs = sorted(eqs, key=lambda x:(-ord(x[-3]), x[-2:]))
gates = {}
for eq in eqs:
    if 'XOR' in eq:
        op = operator.xor
    elif 'OR' in eq:
        op = operator.or_
    elif 'AND' in eq:
        op = operator.and_
    
    gates[eq[-3:]] = (eq[0:3], eq[-10:-7], op)

wrong = set()
for key, gate in gates.items():
    if key != 'z45' and key[0] == 'z' and operator.xor not in gate:
        wrong.add(key)



base_gates = {}
def update_wires(wire):
    if wire in base_gates:
        return base_gates[wire]
    elif wire in wires:
        return wire

    (A,B,op) = gates[wire]
    base_gates[wire] = (update_wires(A), update_wires(B), op)
    return base_gates[wire]

new_gates = {}
for wire in gates:
    new_gates[wire] = update_wires(wire)

for gate in gates.keys():
    if gate == 'z00'or gate == 'z45':
        continue
    if gate[0] != 'z':
        break
    num = gate[1:]
    A, B, _ = gates[gate]
    if new_gates.get(A) and new_gates.get(B):
        A1, B1, op1 =  new_gates.get(A)
        A2, B2, op2 =  new_gates.get(B)
        if A1[1:] == num and B1[1:] == num and op1 == operator.xor:
            pass
        elif A2[1:] == num and B2[1:] == num and op2 == operator.xor:
            pass
        else:
            wrong.add(gate)
    else:
        wrong.add(gate)
    
print(wrong)

print(",".join(sorted(["vvr", "z08", "bkr", "rnq", "z28", "tfb", "mqh", "z39"])))
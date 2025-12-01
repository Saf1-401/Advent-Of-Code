with open("Day5/input.txt", "r") as file:
    order_pairs, sequences = file.read().split('\n\n')
    order_pairs = order_pairs.split('\n')
    sequences = [sequence.split(",") for sequence in sequences.split('\n')]

orders = {}
for pair in order_pairs:
    num1, num2 = int(pair[:2]), int(pair[3:])
    orders.setdefault(num1, []).append(num2)
    orders.setdefault(num2, [])

unordered = [
    sequence for sequence in sequences
    if not all(int(sequence[i+1]) in orders[int(sequence[i])] for i in range(len(sequence) - 1))
]

for sequence in unordered:
    sorted(sequence, key=lambda num:orders[int(num)])
    for i in range(len(sequence)):
        for j in range(i+1, len(sequence)):
            if int(sequence[i]) not in orders[int(sequence[j])]:
                sequence[i], sequence[j] = sequence[j], sequence[i]

total = sum(int(seq[len(seq) // 2]) for seq in unordered)

print(total)
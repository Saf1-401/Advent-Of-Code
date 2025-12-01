with open("Day5/input.txt", "r") as file:
    order_pairs, sequences = file.read().split('\n\n')
    order_pairs = order_pairs.split('\n')
    sequences = [sequence.split(",") for sequence in sequences.split('\n')]

order = {}
for pair in order_pairs:
    num1, num2 = int(pair[:2]), int(pair[3:])
    order.setdefault(num1, []).append(num2)
    order.setdefault(num2, [])

ordered = [
    sequence for sequence in sequences
    if all(int(sequence[i+1]) in order[int(sequence[i])] for i in range(len(sequence) - 1))
]

total = sum(int(seq[len(seq) // 2]) for seq in ordered)

print(total)
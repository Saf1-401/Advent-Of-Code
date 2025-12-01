import re

# Read input from file
with open("sample.txt", "r") as file:
    text = file.read()

# Split the text by "don't()" sections
sections = re.split(r"don't\(\)", text)
print(sections)
# Function to calculate the total product from 'mul(x,y)' patterns
def calculate_mul_total(muls_text):
    mul_matches = re.findall(r"mul\((\d{1,3}),(\d{1,3})\)", muls_text)
    return sum(int(x) * int(y) for x, y in mul_matches)

# Initialize the total sum
total = calculate_mul_total(sections[0])  # First section before 'don't()'

# Process sections after 'do()' occurrences
for section in sections[1:]:
    if "do()" in section:
        _, enabled_part = section.split('do()', 1)
        total += calculate_mul_total(enabled_part)

print(total)
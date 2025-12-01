with open("Day19\input.txt", "r") as file:
    lines = file.read().splitlines()

towels = [towel.strip() for towel in lines[0].split(",")]
towels.sort(key=len, reverse=True)
designs = lines[2:len(lines)]

total = 0

def match(design: str):
    if design == "":
        return True
    elif design in end:
        return False
    
    for towel in towels:
        if design.startswith(towel) and match(design[len(towel):]):
            return True
        
    end.add(design)
    return False

end = set()       
for design in designs:
    if match(design):
        total += 1
    

print(total)
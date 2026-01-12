with open("Day19\input.txt", "r") as file:
    lines = file.read().splitlines()

towels = [towel.strip() for towel in lines[0].split(",")]
towels.sort(key=len, reverse=True)
designs = lines[2:len(lines)]

total = 0

def match(design: str):

    if design == "":
        return 1
    elif design in valid:
        return valid.get(design)
    elif design in end:
        return 0
    
    for towel in towels:
        if design.startswith(towel):
            num = match(design[len(towel):])
            if num:
                if valid.get(design):
                    valid.update({design : valid.get(design) + num})
                else:
                    valid.update({design : num})
        
    if design not in valid: 
        end.add(design)
        return 0
    
    return valid.get(design)
    
for design in designs:
    valid = {}
    end = set()
    match(design)
    if valid.get(design):
        total += valid.get(design)
    
print(total)
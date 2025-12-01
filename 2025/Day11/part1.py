input = open("Day11\sample.txt", "r")
text = input.read()
array = text.split(' ')
new_array = []

def blink_transformation(array, blinks):
    if not blinks:
        return array
    
    new_array = []
    for i in range(len(array)):
        if array[i] == "0":
            new_array.append("1")
        elif len(array[i])%2 == 0:
            mid = len(array[i])//2
            new_array.append(str(int(array[i][0:mid])))
            new_array.append(str(int(array[i][mid:len(array[i])])))
        else:
            new_array.append(str(int(array[i])*2024))
    
    return blink_transformation(new_array, blinks-1)

array = blink_transformation(array, 1)
print(len(array))

input.close()
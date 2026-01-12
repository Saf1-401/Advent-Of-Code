input = open("Day11\input.txt", "r")
text = input.read()
array = text.split(' ')

memo = {}

def blink_transformation(num, blinks, sub_total):
    if not blinks:
        memo.update({num + "_" + str(blinks): 1})
        return 1
    
    if memo.get(num + "_" + str(blinks)):
        return memo.get(num + "_" + str(blinks))
    elif num == "0":
        sub_total = blink_transformation("1", blinks-1, sub_total)
    elif len(num)%2 == 0:
        mid = len(num)//2
        sub1 = blink_transformation(str(int(num[0:mid])), blinks - 1, sub_total+1)
        sub2 = blink_transformation(str(int(num[mid:len(num)])), blinks -1, sub_total+1)
        sub_total = sub1 + sub2
    else:
        sub_total = blink_transformation(str(int(num)*2024), blinks - 1, sub_total)

    memo.update({num + "_" + str(blinks): sub_total})
    return memo.get(num + "_" + str(blinks))

total =  0
for num in array:
    total += blink_transformation(num, 75, 0)

print(total)



input.close()
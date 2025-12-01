input = open("Day14\input.txt", "r")
text = input.read()
array = text.split("\n")

robots = []
for robot in array:
    nums = robot.split("=")
    pos = tuple(map(int, nums[1][:-2].split(",")))
    move = tuple(map(int, nums[2].split(",")))
    robots.append([pos, move])

x_bound, y_bound = 11, 7

for _ in range(100):
    for robot in robots:
        x, y = robot[0][0], robot[0][1]
        x_move, y_move = robot[1][0], robot[1][1]
        robot[0] = ((x+x_move)%x_bound, ((y+y_move)%y_bound))

x_div, y_div = x_bound//2, y_bound//2

quad1, quad2, quad3, quad4 = 0, 0, 0, 0

for robot in robots:
    if robot[0][0] > x_div and robot[0][1] < y_div:
        quad1 += 1
    elif robot[0][0] < x_div and robot[0][1] < y_div:
        quad2 += 1
    elif robot[0][0] < x_div and robot[0][1] > y_div:
        quad3 += 1
    elif robot[0][0] > x_div and robot[0][1] > y_div:
        quad4 += 1

print(quad1*quad2*quad3*quad4)

input.close()


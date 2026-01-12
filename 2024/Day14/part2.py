import matplotlib.pyplot as plt
import numpy as np


input = open("Day14\input.txt", "r")
text = input.read()
array = text.split("\n")

x_bound, y_bound = 101, 103
room = []
for i in range(y_bound):
    row = []
    for j in range(x_bound):
        row.append(0)
    room.append(row)

robots = []
for robot in array:
    nums = robot.split("=")
    pos = tuple(map(int, nums[1][:-2].split(",")))
    move = tuple(map(int, nums[2].split(",")))
    room[pos[1]][pos[0]] += 1
    robots.append([pos, move])

found = False
seconds = 0
while not found:
    seconds +=1
    for robot in robots:
        x, y = robot[0][0], robot[0][1]
        x_move, y_move = robot[1][0], robot[1][1]
        robot[0] = ((x+x_move)%x_bound, ((y+y_move)%y_bound))

        room[y][x] -= 1
        room[(y+y_move)%y_bound][(x+x_move)%x_bound] += 1

    if seconds%103 == 31 and seconds%101 == 68:
        plt.imsave('greyscale_map.png', room, cmap='gray')
        found = True

print(seconds)

input.close()


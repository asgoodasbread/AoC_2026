import math
import re
import numpy as np
import matplotlib.pyplot as plt

with open('inputs/input_day7.txt', 'r') as f:
    content = f.read().splitlines()

test_input = 'A is at 10606,13707\nB is +17,-161 from A\nC is -91,+60 from D\nE is at 10379,13888\nG is +0,-0 from H\nSHOVEL is between F and C\nF is at 9960,13817\nD is between E and B'

grid = {}
def find_point(point):
    if point in grid:
        return grid[point]
    else:
        for line in content:
            if line.split()[0] == point:
                if 'at' in line:
                    matches = re.findall(r'.* is at (-?\d+),(-?\d+)', line)
                    x, y = matches[0]
                    grid[point] = (int(x), int(y))
                    return (int(x), int(y))
                elif 'between' in line:
                    matches = re.findall(r'.* is between ([A-Z]+) and ([A-Z]+)', line)
                    pA, pB = matches[0]
                    grid[pA] = find_point(pA)
                    grid[pB] = find_point(pB)
                    grid[point] = ((grid[pA][0]+grid[pB][0])//2, (grid[pA][1]+grid[pB][1])//2)
                    return ((grid[pA][0]+grid[pB][0])//2, (grid[pA][1]+grid[pB][1])//2)
                elif 'from' in line:
                    matches = re.findall(r'.* is ([-+]\d+),([-+]\d+) from ([A-Z]+)', line)
                    dx, dy, p = matches[0]
                    grid[p] = find_point(p)
                    grid[point] = (grid[p][0] + int(dx), grid[p][1] + int(dy))
                    return (grid[p][0] + int(dx), grid[p][1] + int(dy))

def part_1():
    for line in content:
        if line.split()[0] == 'SHOVEL':
            if 'at' in line:
                matches = re.findall(r'.* is at (-?\d+),(-?\d+)', line)
                x, y = matches[0]
                print(f'The shovel is at {x}, {y}')
            elif 'between' in line:
                matches = re.findall(r'.* is between ([A-Z]+) and ([A-Z]+)', line)
                pA, pB = matches[0]
                grid[pA] = find_point(pA)
                grid[pB] = find_point(pB)
                print(f'SHOVEL is at {(grid[pA][0]+grid[pB][0])//2}, {(grid[pA][1]+grid[pB][1])//2}')
            elif 'from' in line:
                matches = re.findall(r'.* is ([-+]\d+),([-+]\d+) from ([A-Z]+)', line)
                dx, dy, point = matches[0]
                grid[point] = find_point(point)
                print(f'SHOVEL is at {grid[point][0] + int(dx)}, {grid[point][1] + int(dy)}')

# part_1()

# DOES NOT WORK :( 
# layout = {}
# while 'X' not in layout:
#     init = len(layout)
#     for line in content:
#         if 'at' in line:
#             matches = re.findall(r'([A-Z]+) is at (-?\d+),(-?\d+)', line)
#             point, x, y = matches[0]
#             layout[point] = (int(x), int(y))
#         elif 'from' in line:
#             matches = re.findall(r'([A-Z]+) is ([-+]\d+),([-+]\d+) from ([A-Z]+)', line)
#             p, dx, dy, q = matches[0]
#             if p in layout and q not in layout:
#                 layout[q] = (layout[p][0] - int(dx), layout[p][1] - int(dy))
#             elif q in layout and p not in layout:
#                 layout[p] = (layout[q][0] + int(dx), layout[q][1] + int(dy))
#         elif 'between' in line:
#             matches = re.findall(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)', line)
#             p, q, r = matches[0]
#             if p not in layout and q in layout and r in layout:
#                 layout[p] = ((layout[q][0]+ layout[r][0]) // 2, (layout[q][1] + layout[r][1]) // 2)
#             elif r not in layout and p in layout and q in layout:
#                 layout[r] = (2 * layout[p][0] - layout[q][0], 2 * layout[p][1] - layout[q][1])
#             elif q not in layout and p in layout and r in layout:
#                 layout[q] = (2 * layout[p][0] - layout[r][0], 2 * layout[p][1] - layout[r][1])
#     if init == len(layout):
#         print('Stuck at:', len(layout))
#         break

# if 'X' in layout:
#     print(layout['X'])

# x, y = zip(*layout.values())

# plt.scatter(x, y, s = 5)
# plt.axis('equal')
# plt.show()


# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
index = {}
for line in content:
    matches = re.findall(r'[A-Z]+', line)
    for name in matches:
        if name not in index:
            index[name] = len(index)

M = np.zeros((len(content), len(index)))
b = np.zeros((len(content),  2))

for i, line in enumerate(content):
    if 'at' in line:
        matches = re.findall(r'([A-Z]+) is at (-?\d+),(-?\d+)', line)
        point, x, y = matches[0]
        M[i, index[point]] = 1
        b[i, :] = [int(x), int(y)]
    elif 'from' in line:
        matches = re.findall(r'([A-Z]+) is ([-+]\d+),([-+]\d+) from ([A-Z]+)', line)
        p, dx, dy, q = matches[0]
        M[i, index[p]] = 1
        M[i, index[q]] = -1
        b[i, :] = [int(dx), int(dy)]
    elif 'between' in line:
        matches = re.findall(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)', line)
        p, q, r = matches[0]
        M[i, index[p]] = 2
        M[i, index[q]] = -1
        M[i, index[r]] = -1

sol = np.linalg.lstsq(M, b)[0]
print(sol)
print(sol[index['SHOVEL']])
print(sol[index['X']])
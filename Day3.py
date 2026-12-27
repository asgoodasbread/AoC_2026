from collections import defaultdict
import math

content = []

with open('inputs/input_day3.txt', 'r') as f:
    content = f.read()

test_input1 = '#.#.#\n.....\n#.#.#\n.....\n#.#.#\n'
test_input2 = '#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#\n'
test_input3 = '..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..\n'

def get_coordinates(grid):
    l = []
    for row, line in enumerate(grid.split()):
        for col, c in enumerate(line):
            if c == '#':
                l.append((row, col))
    return l



def part_1():
    points = get_coordinates(content)
    squares = 0
    
    for point in points:
        x, y = point
        for right_point in points:
            rx, ry = right_point[0], right_point[1]
            if rx == x and ry > y:
                side_length = abs(ry - y)
                if ((x + side_length, y)) in points and ((rx + side_length, ry) in points):
                    squares += 1
    print(squares)

#part_1()

def part_2():
    points = get_coordinates(content)
    total_squares = 0

    for point in points:
        x, y = point
        for other_point in points:
            if point != other_point:
                ox, oy = other_point[0], other_point[1]
                dx = ox - x
                dy = oy - y
                if ((x + dy, y - dx)) in points and ((ox + dy, oy - dx)) in points:
                    total_squares += 1
    print(total_squares//4)

part_2()
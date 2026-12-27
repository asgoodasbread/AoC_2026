from collections import Counter, deque
import math

content = []

with open('inputs/input_day2.txt', 'r') as f:
    content = list(f.read().strip())

route = list('roygbv')
# vbgyor
# vvvvvv
# program = deque(list('vbgyor'))
program = deque(content)

pos = {value: idx for idx, value in enumerate(route)}

def part_1(program):
    res = 0
    idx = 0
    
    while program:
        current_step = program.popleft()
        if current_step == route[idx] and res == 0:
            idx += 1
            res += 1
        res += (pos[current_step] - idx) % len(route)
        if pos[current_step] == idx:
            res += len(route)
        idx = (pos[current_step]) % len(route)
    print('Result:', res)

part_1(program)


def part_2():
    n = len(route)

    # Distance matrix
    matrix = [[(j - i - 1) % n + 1 for j in range(n)] for i in range(n)]
    left = Counter(content)
    order = []
    current = 'r'
    while left:
        current = max(left, key=lambda c: matrix[pos[current]][pos[c]])
        order.append(current*left.pop(current))
    part_1(deque(list(''.join(order))))

part_2()
import math
import re

with open('inputs/input_day8.txt', 'r') as f:
    content = f.read().splitlines()

test_input = 'Seed: abcde\nPassword start: 60\nPassword length: 8'.splitlines()

# Parse input
seed, start, length = 0, 0, 0
for line in content:
    if 'Seed' in line:
        matches = re.findall(r'Seed:\s+([a-z]+)', line)
        seed = matches[0]
    elif 'start' in line:
        matches = re.findall(r'Password start:\s+(\d+)', line)
        start = int(matches[0])
    elif 'length' in line:
        matches = re.findall(r'Password length: (\d+)', line)
        length = int(matches[0])


def part_1():
    print(seed, start, length)
    gen_pass = seed
    idx = 0
    rev_length = idx + 1
    while len(gen_pass) < (start+length):
        gen_pass += gen_pass[idx:idx+rev_length][::-1]
        idx += 1
        rev_length = idx + 1
    print(gen_pass[start-1:start+length-1])

part_1()

new_start = start + 100000000000000

def get_index_letter(idx):
    while idx >= len(seed):
        t = idx - len(seed)
        k = (math.isqrt(8*t+1)-1)//2
        j = t - (k*(k+1)//2)
        idx = 2*k - j
    return seed[idx]

res = ''
for i in range(new_start, new_start + length):
    res += get_index_letter(i-1)

print(res)
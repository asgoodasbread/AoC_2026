import math
from collections import Counter

with open('inputs/input_day4.txt', 'r') as f:
    content = f.read().split()

test_input1 = str('rgbrgbrgbr\n?rv\no??v???y\n??bg?v??\n??b?????\n???').split()
test_input2 = 'rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r'.split()

# If there are more illegible colors find the shortest sequence
def find_sequence(line):
    for length in range(1, len(line) + 1):
        pattern = {}
        valid = True
        for idx, ch in enumerate(line):
            if ch == '?':
                continue
            else:
                if idx % length not in pattern:
                    pattern[idx % length] = ch
                elif pattern[idx % length] == ch:
                    continue
                else:
                    valid = False
                    break
        if valid:
            return length
    return -1


instructions = 0
print(''.join(content))

for line in ''.join(content).split():
    instructions += find_sequence(line)

for line in test_input2:
    print(line)

print('\n', instructions, sep='')
from collections import Counter
import math

content = []

with open('inputs/input_day1.txt', 'r') as f:
    content = list(map(int, f.read().split()))

counts = {}
for item in content:
    counts[item] = counts.get(item, 0) + 1

# Most common Part 1
print(math.prod(k for k, _ in Counter(counts).most_common(3)))

# Least common Part 2
most_common = Counter(counts).most_common()
smost_common = sorted(most_common, key=lambda x: x[1], reverse=True)
print(math.prod(k for k, _ in smost_common[-3:]))
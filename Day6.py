import math
import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter, defaultdict

with open('inputs/input_day6.txt', 'r') as f:
    content = f.read().split()

test_input = '7-8 6-9,8 1-4,6 5-7,6,2 9-2,4 3-1 8-3'.split()

connections = defaultdict(set)
for connection in content:
    source, dest = connection.split('-')
    dest = list(map(int, dest.split(',')))
    
    # Add connections both ways
    for d in dest:
        connections[int(source)].add(d)
        connections[d].add(int(source))

def part_1():
    scores = {}
    for key, _ in connections.items():
        distance = {key: 0}
        current = [key]
        while current:
            visited = []
            for node in current:
                for neighbour in connections[node]:
                    if neighbour not in distance:
                        distance[neighbour] = distance[node] + 1
                        visited.append(neighbour)
            current = visited
        scores[key] = sum(distance.values())

    print(scores)
    print(min(scores, key=scores.get))

# part_1()

def find_distances(start):
    for _, _ in connections.items():
        distance = {start: 0}
        current = [start]
        while current:
            visited = []
            for node in current:
                for neighbour in connections[node]:
                    if neighbour not in distance:
                        distance[neighbour] = distance[node] + 1
                        visited.append(neighbour)
            current = visited
        return distance


def get_steps(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

lights_grid_test = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
lights_grid = {1: (47, 30), 2: (29, 59), 3: (56, 35)}


target = 2026
c1 = find_distances(1)[target]
c2 = find_distances(2)[target]
c3 = find_distances(3)[target]

possible_matches = []
for x in range(1000):
    for y in range(1000):
        d1 = get_steps(lights_grid[1], (x, y))
        d2 = get_steps(lights_grid[2], (x, y))
        d3 = get_steps(lights_grid[3], (x, y))
        
        if d1 == c1 and d2 == c2 and d3 == c3:
            possible_matches.append((x, y))

print(possible_matches) # (30, 50) correct answer
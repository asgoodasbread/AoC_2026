import math
from itertools import permutations
from collections import deque
import heapq
from functools import cache
from warnings import deprecated
import time

with open('inputs/input_day10.txt', 'r') as f:
    content = f.read()

grids = [block.splitlines() for block in content.split('\n\n')]

def bfs(grid, start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
            nx = r + dr
            nc = c + dc
            if grid[nx][nc] != '#' and (nx, nc) not in distances:
                distances[(nx, nc)] = distances[(r, c)] + 1
                queue.append((nx, nc))
    return distances


# For each robot find the best shelter
def min_cost(dist):
    n = len(dist)
    @cache
    def solve(robot, taken):
        if robot == n:
            return 0

        best = float('inf')

        for shelter in range(len(dist[robot])):
            d = dist[robot][shelter]
            if d == float('inf'):
                continue
            if shelter in taken:
                continue
            rest = solve(robot + 1, taken | {shelter})
            best = min(best, d + rest)
        return best
    return solve(0, frozenset())

def part_1():
    totals = []
    for block in grids:
        grid = [[ch for ch in line] for line in block]
        dist = []
        shelters = [(x, y) for x, line in enumerate(grid) for y, ch in enumerate(line) if ch == 'S']
        for x, line in enumerate(grid):
            for y, ch in enumerate(line):
                if ch == '@':    
                    d = bfs(grid, (x, y))
                    dist.append([d.get(s, float('inf')) for s in shelters])
        totals.append(min_cost(dist))
    print(math.prod(totals))

# BFS
@deprecated("Use part_2_aStar() instead")
def bfs_part_2():
    step_counts = []
    for block in grids:
        grid = [[ch for ch in line] for line in block]
        start = tuple((x, y) for x, line in enumerate(grid) for y, ch in enumerate(line) if ch == '@')
        queue = deque([(start, 0)]) # state of robots, steps so far
        visited = {start}
        while queue:
            robots, steps = queue.popleft()
            if all(grid[x][y] == 'S' for x, y in robots) and len(set(robots)) == len(robots):
                step_counts.append(steps)
                break
            for dx, dy in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
                new_robot_positions = []
                for x, y in robots:
                    nx = x + dx
                    ny = y + dy
                    if grid[nx][ny] == '#':
                        nx, ny = x, y
                    new_robot_positions.append((nx, ny))
                new_robot_positions = tuple(new_robot_positions)
                
                if new_robot_positions not in visited:
                    visited.add(new_robot_positions)
                    queue.append((new_robot_positions, steps + 1))
    print(math.prod(step_counts))

def part_2_aStar():
    def h(robots):
        return max(to_shelter[pos] for pos in robots)
    step_counts = []
    for block in grids:
        grid = [[ch for ch in line] for line in block]
        start = tuple((x, y) for x, line in enumerate(grid) for y, ch in enumerate(line) if ch == '@')
        shelters = [(x, y) for x, line in enumerate(grid) for y, ch in enumerate(line) if ch == 'S']
        to_shelter = {}
        for s in shelters:
            for pos, d in bfs(grid, s ).items():
                to_shelter[pos] = min(d, to_shelter.get(pos, float('inf')))
        heap = [(h(start), 0, start)]
        best = {start: 0}
        while heap:
            f, steps, robots = heapq.heappop(heap)
            if steps > best[robots]:
                continue
            if all(grid[x][y] == 'S' for x, y in robots):
                step_counts.append(steps)
                break
            for dx, dy in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
                new_robot_positions = []
                for x, y in robots:
                    nx = x + dx
                    ny = y + dy
                    if grid[nx][ny] == '#':
                        nx, ny = x, y
                    new_robot_positions.append((nx, ny))
                new_robot_positions = tuple(new_robot_positions)
                new_steps = steps + 1
                if new_steps < best.get(new_robot_positions, float('inf')):
                    best[new_robot_positions] = new_steps
                    heapq.heappush(heap, (new_steps + h(new_robot_positions), new_steps, new_robot_positions))
    print(math.prod(step_counts))

start = time.perf_counter()
part_2_aStar()
elapsed = time.perf_counter() - start
print(f'{elapsed:.4f} s')
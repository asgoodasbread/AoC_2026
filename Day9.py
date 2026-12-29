import math
import time
from warnings import deprecated

start = time.perf_counter()

with open('inputs/input_day9.txt', 'r') as f:
    content = f.read().splitlines()

test_input1 = '...#..\n......\nF...F.\nL..7..\n......\n...#..'.splitlines()
test_input2 = 'F-7\n|#|\nL-J'.splitlines()
test_input3 = '..........\n.|.F..|...\n..|....-..\n...L.F-..J\nL...#...-.\n.....-...|\n..7#L..|..\n|.........\n..||..-.-.\n..........'.splitlines()

for line in test_input1:
    print(line)
sign_lookup_table = {
    '|': [(-1, 0), (1, 0), 2],
    '-': [(0, -1), (0, 1), 3],
    'F': [(1, 0), (0, 1), 5],
    '7': [(1, 0), (0, -1), 7],
    'L': [(-1, 0), (0, 1), 11],
    'J': [(-1, 0), (0, -1), 13],
}

def check_neighbour(grid, x, y, dx, dy):
    nx = x + dx
    ny = y + dy
    if nx >= len(grid) or nx < 0 or ny < 0 or ny >= len(grid[0]) or grid[nx][ny] == '#':
        return False
    elif grid[nx][ny] == '.':
        return None
    else:
        neighbour_directions = sign_lookup_table[grid[nx][ny]][:2]
        return (-dx, -dy) in neighbour_directions

def get_grid_milliseconds(grid):
    res = 0
    for row, line in enumerate(grid):
        for col, ch in enumerate(line):
            if ch not in sign_lookup_table:
                continue
            res += sign_lookup_table[ch][2] * (1 + row + 1000 * col)
    print(res)

grid = [list(line) for line in content]
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
change = True

while change:
    change = False
    for x, line in enumerate(grid):
        for y, ch in enumerate(line):
            if ch == '.':
                dir_check = {}
                for i, dir in enumerate(directions):
                    dir_check[dir] = check_neighbour(grid, x, y, directions[i][0], directions[i][1])
                candidates = []
                for key, value in sign_lookup_table.items():
                    fits = True
                    for step, check in dir_check.items():
                        uses = step in value[:2]
                        if check is not None and check != uses:
                            fits = False
                    if fits:
                        candidates.append(key)
                if len(candidates) == 1:
                    grid[x][y] = candidates[0]
                    change = True

get_grid_milliseconds(grid)

def get_candidates(grid, x ,y):
    dir_check = {}
    for i, dir in enumerate(directions):
        dir_check[dir] = check_neighbour(grid, x, y, directions[i][0], directions[i][1])
    candidates = []
    for key, value in sign_lookup_table.items():
        fits = True
        for step, check in dir_check.items():
            uses = step in value[:2]
            if check is not None and check != uses:
                fits = False
        if fits:
            candidates.append(key)
    return candidates

def deduce(grid, todo):
    while todo:
        pos = todo.pop()
        x, y = pos
        if pos[0] < 0 or pos[0] >= len(grid) or pos[1] < 0 or pos[1] >= len(grid[0]) or grid[pos[0]][pos[1]] != '.':
            continue
        cands = get_candidates(grid, pos[0], pos[1])
        if len(cands) == 0:
            return False
        if len(cands) == 1:
            grid[x][y] = cands[0]
            for dir in directions:
                todo.append((x + dir[0], y + dir[1]))
    return True

# Grid after part 1
for line in grid:
    print(''.join(line))

@deprecated("Use all_connections() instead")
def check_loop(grid):
    total = len([ch for line in grid for ch in line if ch != '#'])
    for x, line in enumerate(grid):
        for y, ch in enumerate(line):
            if ch != '.' and ch != '#':
                count = 0
                cx, cy = x, y
                dx, dy = sign_lookup_table[ch][0]
                while True:
                    cx += dx
                    cy += dy
                    count += 1
                    if grid[cx][cy] == '.':
                        break
                    elif (cx, cy) == (x, y):
                        if count < total:
                            return False
                        else:
                            break
                    else:
                        dir0, dir1 = sign_lookup_table[grid[cx][cy]][0], sign_lookup_table[grid[cx][cy]][1]
                        if dir0 == (-dx, -dy):
                            dx, dy = (dir1[0], dir1[1])
                        else:
                            dx, dy = (dir0[0], dir0[1])
    return True

# g1 = [['F', '7'], ['L', 'J']]
# g2 = [['F', '7'], ['L', 'J'], ['.', '.']]
# print(check_loop(g2))


def all_connections(grid):
    total = len([ch for line in grid for ch in line if ch != '#'])
    all_positions = [(x, y) for x, line in enumerate(grid) for y, ch in enumerate(line) if ch != '#']
    start = all_positions[0]
    seen = {start}
    current = [start]
    while current:
        pos = current.pop()
        x, y = pos
        if grid[x][y] == '.':
            for dir in directions:
                dx, dy = dir
                if check_neighbour(grid, x, y, dx, dy) is not False and (x + dx, y + dy) not in seen:
                    seen.add((x+dx, y+dy))
                    current.append((x+dx, y+dy))
        else:
            dirs = sign_lookup_table[grid[x][y]][:2]
            for dir in dirs:
                dx, dy = dir
                if check_neighbour(grid, x, y, dx, dy) is not False and (x + dx, y + dy) not in seen:
                    seen.add((x+dx, y+dy))
                    current.append((x+dx, y+dy))
    return len(seen) == total

def solve_grid(grid, todo):
    if not deduce(grid, todo) or not all_connections(grid):
        return None
    
    best_dot = None
    for x, line in enumerate(grid):
        for y, ch in enumerate(line):
            if ch == '.':
                candidates = get_candidates(grid, x, y)
                if best_dot == None or len(best_dot) - 1 > len(candidates):
                    best_dot = [(x, y)] + candidates
    if best_dot is None:
        return grid
    for cand in best_dot[1:]:
        cpy_grid = [row[:] for row in grid]
        cpy_grid[best_dot[0][0]][best_dot[0][1]] = cand
        x, y = best_dot[0][0], best_dot[0][1]
        new_neighbours = [(x + dir[0], y + dir[1]) for dir in directions]
        res = solve_grid(cpy_grid, new_neighbours)
        if res is not None:
            return res
    return None

all_positions = [(x, y) for x, line in enumerate(grid) for y, _ in enumerate(line)]
new_grid = solve_grid(grid, all_positions)
if new_grid is not None:
    get_grid_milliseconds(new_grid)

elapsed = time.perf_counter() - start
print(f'{elapsed:.4f} s')
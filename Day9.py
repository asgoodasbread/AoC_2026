import math

with open('inputs/input_day9.txt', 'r') as f:
    content = f.read().splitlines()

test_input1 = '...#..\n......\nF...F.\nL..7..\n......\n...#..'.splitlines()
test_input2 = 'F-7\n|#|\nL-J'.splitlines()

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

print('Part 1:', get_grid_milliseconds(grid))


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

def deduce(grid):
    change = True
    while change:
        change = False
        for x, line in enumerate(grid):
            for y, ch in enumerate(line):
                if ch == '.':
                    candidates = get_candidates(grid, x, y)
                    if len(candidates) == 1:
                        grid[x][y] = candidates[0]
                        change = True
                    elif len(candidates) == 0:
                        return False
    return True


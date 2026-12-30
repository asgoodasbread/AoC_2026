# 🎄 Advent of Code 2026

![Stars](https://img.shields.io/badge/stars-20%2F24-yellow)
![Days](https://img.shields.io/badge/days%20completed-10%2F12-green)
![Python](https://img.shields.io/badge/python-3.14-blue)

My Python solutions for [Advent of Code 2026](https://adventofcode.com/2026).

## Progress

| Day | Puzzle | Part 1 | Part 2 | Approach |
|:---:|--------|:------:|:------:|----------|
| [1](Day1.py) | [Dusty Shed](https://adventofcode.com/2026/day/1) | ⭐ | ⭐ | Frequency counting |
| [2](Day2.py) | [Fulminating Farmland](https://adventofcode.com/2026/day/2) | ⭐ | ⭐ | Modular arithmetic, greedy ordering |
| [3](Day3.py) | [Foggy Forest](https://adventofcode.com/2026/day/3) | ⭐ | ⭐ | Finding squares by rotating point pairs |
| [4](Day4.py) | [Perilous Pier](https://adventofcode.com/2026/day/4) | ⭐ | ⭐ | Shortest repeating pattern with wildcards |
| [5](Day5.py) | [Rhythmic Factory](https://adventofcode.com/2026/day/5) | ⭐ | ⭐ | Breadth-first search over calculator states |
| [6](Day6.py) | [Obscured Airfield](https://adventofcode.com/2026/day/6) | ⭐ | ⭐ | Breadth-first search, Manhattan distances |
| [7](Day7.py) | [Lava Flows](https://adventofcode.com/2026/day/7) | ⭐ | ⭐ | Recursion, linear least squares |
| [8](Day8.py) | [Word Pass](https://adventofcode.com/2026/day/8) | ⭐ | ⭐ | Direct index calculation instead of building the string |
| [9](Day9.py) | [Peaceful Parlor](https://adventofcode.com/2026/day/9) | ⭐ | ⭐ | Constraint propagation, backtracking |
| [10](Day10.py) | [Icy Expanse](https://adventofcode.com/2026/day/10) | ⭐ | ⭐ | Memoized shelter assignment, A* search over robot positions |

⭐ solved · 🚧 in progress

## Benchmarks

Median time to run each script, including Python startup (about 25 ms) and imports.

| Day | Time | What the script runs |
|:---:|-----:|----------------------|
| 1 | 29 ms | Both parts |
| 2 | 28 ms | Both parts |
| 3 | 32.3 s | Part 2 |
| 4 | 114 ms | One solver |
| 5 | 106 ms | Part 2 |
| 6 | 1.25 s | Part 2 |
| 7 | 604 ms | Part 2 |
| 8 | 41 ms | Both parts |
| 9 | 19.2 s | Both parts |
| 10 | 1.64 s | Part 2 |

Measured on an AMD Ryzen 5 7600 with Windows 11 and Python 3.14.8. Five runs per day, three for Days 3 and 9.

## Running the solutions

Days 6 and 7 need a few packages. The other days only use the standard library.

```
pip install numpy networkx matplotlib
```

Save your own puzzle input as `inputs/input_day<N>.txt`, then run a day from the repository root:

```
python Day1.py
```

On some days the Part 1 call is commented out or left out. Uncomment or add `part_1()` in the file to run it.

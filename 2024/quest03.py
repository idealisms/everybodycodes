import collections
import functools
import heapq
import itertools
import math
import os
import re


def read_notes(part):
  quest = int(re.search(r'quest(\d+)', os.path.basename(__file__))[1])
  path = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'quest{quest:02d}notes{part}.txt')
  if not os.path.exists(path):
    return None
  return open(path).read().rstrip('\n')


notes1 = read_notes(1)
notes2 = read_notes(2)
notes3 = read_notes(3)

notes1test = '''..........
..###.##..
...####...
..######..
..######..
...####...
..........'''

grid1 = notes1.splitlines()
grid2 = notes2.splitlines()

DIRS = (
  (0, 1),
  (0, -1),
  (-1, 0),
  (1, 0),
)

def solve(grid):
  R, C = len(grid), len(grid[0])
  out = [[0] * C for _ in range(R)]
  for r in range(R):
    for c in range(C):
      if grid[r][c] == '#':
        out[r][c] = 1

  d = 1
  has_changed = True
  while has_changed:
    has_changed = False
    for r in range(1, R - 1):
      for c in range(1, C - 1):
        if all(out[r + dr][c + dc] >= d for dr, dc in DIRS):
          out[r][c] = d + 1
          has_changed = True
    d += 1
  return sum(out[r][c] for r in range(R) for c in range(C))

print(solve(grid1))
print(solve(grid2))

notes3test = '''..........
..###.##..
...####...
..######..
..######..
...####...
..........'''

ADIRS = (
  (-1, -1),
  (1, 1),
  (-1, 1),
  (1, -1),
) + DIRS
pts = {}
for r, line in enumerate(notes3.splitlines()):
  for c, ch in enumerate(line):
    if ch == '#':
      pts[(r, c)] = 1

d = 1
has_changed = True
while has_changed:
  has_changed = False
  for (r, c), pd in pts.items():
      if pd == d and all((r + dr, c + dc) in pts and pts[(r + dr, c + dc)] >= d for dr, dc in ADIRS):
        pts[(r, c)] = d + 1
        has_changed = True
  d += 1
print(sum(pts.values()))

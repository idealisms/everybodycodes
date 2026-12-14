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

runics = notes1.splitlines()[0][6:].split(',')
text = notes1.splitlines()[-1]

part1 = 0
for rune in runics:
    for word in re.split('\\W', text):
        if rune in word:
            part1 += 1
print(part1)


lines2 = notes2.splitlines()
runics = lines2[0].split(':')[1].split(',')
runset = set((r for r in runics))
runset.update((''.join(reversed(r)) for r in runics))

part2 = 0
for r in range(2, len(lines2)):
    word = lines2[r]
    is_symbol = [0] * len(word)
    for rune in runset:
        start = word.find(rune)
        while start != -1:
            for i in range(start, start + len(rune)):
                is_symbol[i] = 1
            start = word.find(rune, start + 1)
    part2 += sum(is_symbol)
print(part2)


lines3 = notes3.splitlines()
runics = lines3[0].split(':')[1].split(',')
runset = set((r for r in runics))
runset.update((''.join(reversed(r)) for r in runics))

grid = lines3[2:]
R, C = len(grid), len(grid[0])
out = [[0] * C for _ in range(R)]

for r, word in enumerate(grid):
    word = word + word
    for rune in runset:
        start = word.find(rune)
        while start != -1 and start < C:
            for c in range(start, start + len(rune)):
                out[r][c % C] = 1
            start = word.find(rune, start + 1)

for c in range(C):
    word = ''.join(grid[r][c] for r in range(R))
    for rune in runset:
        start = word.find(rune)
        while start != -1:
            for r in range(start, start + len(rune)):
                out[r][c] = 1
            start = word.find(rune, start + 1)

print(sum(out[r][c] for r in range(R) for c in range(C)))

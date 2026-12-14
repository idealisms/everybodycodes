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

counts = collections.Counter(notes1)
print(counts['B'] + counts['C'] * 3)

total = 0
for i in range(0, len(notes2), 2):
    counts = collections.Counter(notes2[i:i + 2])
    total += counts['B'] + counts['C'] * 3 + counts['D'] * 5 + (2 if counts['x'] == 0 else 0)
print(total)

total = 0
for i in range(0, len(notes3), 3):
    counts = collections.Counter(notes3[i:i + 3])
    total += counts['B'] + counts['C'] * 3 + counts['D'] * 5
    if counts['x'] == 0:
        total += 6
    elif counts['x'] == 1:
        total += 2
print(total)
